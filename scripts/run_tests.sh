#!/usr/bin/env bash
# Run overlay tests against a Horizon checkout (needed for src.* and deps).
# Usage: bash scripts/run_tests.sh [--checkout-only] [pytest-args...]
#
# If HORIZON is set, use that checkout as-is (CI and the weekly canary pass
# an already-prepared tree). Otherwise default to /tmp/horizon and check out
# the commit in data/horizon.lock, fetching if the tree is missing or stale.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)

checkout_only=0
if [[ "${1:-}" == --checkout-only ]]; then
  checkout_only=1
  shift
fi

read_lock() {
  local lock=$ROOT/data/horizon.lock
  repository=$(sed -n 's/^repository=//p' "$lock")
  ref=$(sed -n 's/^ref=//p' "$lock")
  if [[ -z $repository || ! $ref =~ ^[0-9a-f]{40}$ ]]; then
    echo "data/horizon.lock must name a repository and a full commit SHA" >&2
    exit 1
  fi
}

ensure_locked_checkout() {
  local dest=$1 remote=$2 sha=$3
  if [[ -e $dest && ! -e $dest/.git && ! -f $dest/HEAD ]]; then
    echo "$dest exists but is not a git checkout; refusing to overwrite it" >&2
    exit 1
  fi
  if [[ ! -e $dest ]]; then
    mkdir -p "$dest"
    git -C "$dest" init --quiet
  fi
  if [[ $(git -C "$dest" rev-parse --verify --quiet HEAD) == "$sha" ]]; then
    return 0
  fi
  if ! git -C "$dest" cat-file -e "${sha}^{commit}" 2>/dev/null; then
    if ! GIT_TERMINAL_PROMPT=0 git -C "$dest" fetch --depth 1 "$remote" "$sha"; then
      echo "Cannot fetch $sha into $dest from $remote" >&2
      exit 1
    fi
  fi
  if ! git -C "$dest" cat-file -e "${sha}^{commit}" 2>/dev/null; then
    echo "Cannot find commit $sha in $dest after fetch" >&2
    exit 1
  fi
  if ! git -C "$dest" checkout --detach --quiet "$sha"; then
    echo "Cannot check out $sha at $dest (clean or move the tree, or set HORIZON= to use it as-is)" >&2
    exit 1
  fi
  local actual
  actual=$(git -C "$dest" rev-parse HEAD)
  if [[ $actual != "$sha" ]]; then
    echo "Failed to check out $sha at $dest (HEAD is $actual)" >&2
    exit 1
  fi
}

if [[ -n ${HORIZON+x} ]]; then
  if [[ -z $HORIZON || ! -f $HORIZON/pyproject.toml ]]; then
    echo "HORIZON=${HORIZON:-} is not a Horizon checkout (missing pyproject.toml)" >&2
    exit 1
  fi
else
  read_lock
  HORIZON=${HORIZON_DEFAULT:-/tmp/horizon}
  ensure_locked_checkout "$HORIZON" \
    "${HORIZON_REMOTE:-https://github.com/${repository}.git}" "$ref"
fi

if [[ $checkout_only -eq 1 ]]; then
  git -C "$HORIZON" rev-parse HEAD
  exit 0
fi

if ! command -v uv >/dev/null; then
  echo "uv is required: https://docs.astral.sh/uv/" >&2
  exit 1
fi

cd "$HORIZON"
uv sync

export PYTHONPATH="$ROOT/scripts:$ROOT/wechat/scripts:$HORIZON${PYTHONPATH:+:$PYTHONPATH}"
uv run --with pytest python -m pytest "$ROOT/scripts" "$ROOT/wechat/scripts" "$@"
