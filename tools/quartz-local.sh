#!/usr/bin/env bash
set -euo pipefail
mode="${1:-build}"
[[ "$mode" == build || "$mode" == serve ]] || exit 2
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
engine="${QUARTZ_DIR:-${TMPDIR:-/tmp}/agentic-work-atlas-quartz-v5}"
if [[ ! -d "$engine/.git" ]]; then
  git clone --depth 1 --branch v5.6.0 https://github.com/jackyzha0/quartz "$engine"
fi
[[ "$(git -C "$engine" rev-parse HEAD)" == "c133b7950103698a4fdeb8262f14642c1523d9da" ]]
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
python3 "$root/tools/quartz-stage.py" "$stage/content"
cp "$root/quartz.config.yaml" "$engine/quartz.config.yaml"
cp "$root/quartz-overrides/styles/"*.scss "$engine/quartz/styles/"
mkdir -p "$engine/quartz/static/fonts"
cp -R "$root/static/fonts/." "$engine/quartz/static/fonts/"
cd "$engine"
npm ci
npx quartz plugin install
args=(build -d "$stage/content")
if [[ "$mode" == serve ]]; then args+=(--serve); fi
npx quartz "${args[@]}"
