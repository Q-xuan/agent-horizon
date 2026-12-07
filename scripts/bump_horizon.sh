#!/usr/bin/env bash
# Point data/horizon.lock at a new upstream commit.
# Usage: bash scripts/bump_horizon.sh [<40-char sha> | <branch or tag>]   (default: upstream HEAD)
set -euo pipefail

lock=$(cd "$(dirname "$0")/.." && pwd)/data/horizon.lock
repository=$(sed -n 's/^repository=//p' "$lock")
target=${1:-HEAD}

if [[ $target =~ ^[0-9a-f]{40}$ ]]; then
  ref=$target
else
  ref=$(git ls-remote "https://github.com/${repository}.git" "$target" | awk 'NR==1{print $1}')
fi
if [[ ! $ref =~ ^[0-9a-f]{40}$ ]]; then
  echo "Cannot resolve '$target' in ${repository} to a full commit SHA" >&2
  exit 1
fi

printf 'repository=%s\nref=%s\n' "$repository" "$ref" > "$lock"
echo "Pinned ${repository} at ${ref}. Run: bash scripts/run_tests.sh  (no HORIZON=; it checks out this pin)"
