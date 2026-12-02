#!/usr/bin/env python3
"""Private Raw archive: content-addressed S3 writes and authenticated verification.

Run from a trusted checkout, with a dedicated R2 bucket credential.
No private raw bytes or credentials are written into the Git checkout.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

import compile_registry as registry


def client_from_env():
    # Optional dependency, deliberately not imported by Registry or offline lint.
    import boto3
    from botocore.config import Config

    account = os.environ.get("R2_ACCOUNT_ID", "")
    if not re.fullmatch(r"[0-9a-f]{32}", account):
        raise ValueError("R2_ACCOUNT_ID must be the Cloudflare account ID")
    access = os.environ.get("R2_ACCESS_KEY_ID")
    secret = os.environ.get("R2_SECRET_ACCESS_KEY")
    if not access or not secret:
        raise ValueError("dedicated R2 access key and secret are required")
    return boto3.client(
        "s3", endpoint_url=f"https://{account}.r2.cloudflarestorage.com",
        region_name="auto", aws_access_key_id=access, aws_secret_access_key=secret,
        config=Config(signature_version="s3v4", connect_timeout=10, read_timeout=60,
                      retries={"mode": "standard", "total_max_attempts": 3}),
    )


def verified_bytes(client, entry: dict) -> bytes:
    registry.validate_r2_entry(entry["raw_file"], entry)
    response = client.get_object(Bucket=registry.R2_BUCKET, Key=entry["raw_object_key"])
    body = response["Body"]
    try:
        # One extra byte detects longer objects without trusting response headers.
        content = body.read(entry["object_size"] + 1)
    finally:
        body.close()
    if len(content) != entry["object_size"] or hashlib.sha256(content).hexdigest() != entry["object_sha256"]:
        raise ValueError("R2 object size or SHA-256 mismatch")
    actual = registry.r2_compiled_entry(
        entry["raw_file"], content, entry.get("canonical_url"), entry["archived_at"],
        source_identity=entry.get("source_identity"), state=registry.raw_state(entry),
    )
    if actual["body_sha256"] != entry["body_sha256"]:
        raise ValueError("R2 body SHA-256 mismatch")
    return content


def archive(client, root: Path, path: Path, raw_file: str, canonical_url: str | None,
            *, source_identity: str | None = None, state: str = "full") -> dict:
    root = root.resolve()
    path = path.resolve(strict=True)
    if path.is_relative_to(root):
        raise ValueError("private input must be outside the checkout")
    content = path.read_bytes()
    entry = registry.r2_compiled_entry(raw_file, content, canonical_url, registry.now_iso(),
                                       source_identity=source_identity, state=state)
    if state == "index":
        summary = root / registry.expected_summary_path(raw_file)
        entry["indexed_at"] = registry.note_metadata(summary.read_text(encoding="utf-8")).get("indexed_at")
        registry.validate_r2_entry(raw_file, entry)
    # Reject conflicting local/registry state before the remote side effect.
    state = registry.load_registry(root)
    registry.register_r2_compiled(root, state, entry)
    try:
        client.put_object(
            Bucket=registry.R2_BUCKET, Key=entry["raw_object_key"],
            Body=content, ContentType="text/markdown; charset=utf-8", IfNoneMatch="*",
        )
    except Exception as exc:
        # Only an existing object is a legitimate idempotent retry. Never
        # fall back to an unconditional overwrite.
        if getattr(exc, "response", {}).get("ResponseMetadata", {}).get("HTTPStatusCode") != 412:
            raise
    if verified_bytes(client, entry) != content:
        raise ValueError("R2 round-trip bytes differ")
    # Re-read after network I/O; caller must serialize writers to this checkout.
    state = registry.load_registry(root)
    result = registry.register_r2_compiled(root, state, entry)
    registry.save_registry(root, state)
    return result


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=registry.ROOT)
    commands = parser.add_subparsers(dest="command", required=True)
    store = commands.add_parser("archive", help="archive verified private Raw and register compiled source")
    store.add_argument("input", type=Path)
    store.add_argument("raw_file")
    identity = store.add_mutually_exclusive_group(required=True)
    identity.add_argument("--canonical-url")
    identity.add_argument("--source-identity", help="capture:sha256:<normalized body SHA-256> for non-URL sources")
    store.add_argument("--index-capture", action="store_true", help="retain an incomplete historical capture, not source full text")
    for command in ("verify", "fetch"):
        sub = commands.add_parser(command)
        sub.add_argument("raw_file")
        if command == "fetch":
            sub.add_argument("output", type=Path)
    args = parser.parse_args(argv)
    try:
        client = client_from_env()
        root = args.root.resolve()
        if args.command == "archive":
            entry = archive(client, root, args.input, args.raw_file, args.canonical_url,
                            source_identity=args.source_identity,
                            state="index" if args.index_capture else "full")
        else:
            entry = registry.load_registry(root)["items"][args.raw_file]
            if registry.raw_storage(entry) != "r2":
                raise ValueError("not an R2 source")
            content = verified_bytes(client, entry)
            if args.command == "fetch":
                output = args.output.resolve()
                if output.is_relative_to(root):
                    raise ValueError("private output must be outside the checkout")
                fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                with os.fdopen(fd, "wb") as handle:
                    handle.write(content)
        # Only nonsecret evidence identity; never emit raw content or credentials.
        print(json.dumps({k: entry[k] for k in (
            "raw_file", "raw_object_key", "object_sha256", "object_size", "body_sha256"
        )}, ensure_ascii=False))
        return 0
    except (ValueError, OSError, KeyError, ImportError) as exc:
        # No exception text: malformed source fields and paths can be sensitive.
        print(f"raw archive failed: {type(exc).__name__}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"R2 operation failed: {type(exc).__name__}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
