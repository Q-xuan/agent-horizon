#!/usr/bin/env bash
# Run overlay tests against a Horizon checkout (needed for src.* and deps).
# Usage: bash scripts/run_tests.sh [pytest-args...]
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
HORIZON=${HORIZON:-/tmp/horizon}

if [[ ! -f "$HORIZON/pyproject.toml" ]]; then
  git clone --depth 1 https://github.com/Thysrael/Horizon.git "$HORIZON"
fi

if ! command -v uv >/dev/null; then
  echo "uv is required: https://docs.astral.sh/uv/" >&2
  exit 1
fi

cd "$HORIZON"
uv sync

export PYTHONPATH="$ROOT/scripts:$ROOT/wechat/scripts:$HORIZON${PYTHONPATH:+:$PYTHONPATH}"
uv run --with pytest python -m pytest "$ROOT/scripts" "$ROOT/wechat/scripts" "$@"
