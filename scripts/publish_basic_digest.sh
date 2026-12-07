#!/usr/bin/env bash
# Run from the overlay checkout. Only add the two fallback posts to the live Pages tree.
set -euo pipefail

staging=$1
day=$2
git fetch --no-tags --depth=1 origin refs/heads/gh-pages
pages=$(mktemp -d)
trap 'git worktree remove --force "$pages" >/dev/null' EXIT
git worktree add --quiet --detach "$pages" FETCH_HEAD

posts=("_posts/$day-summary-zh.md" "_posts/$day-summary-en.md")
if [[ -e "$pages/${posts[0]}" || -e "$pages/${posts[1]}" ]]; then
    echo "Keeping the existing $day edition on gh-pages."
    exit 0
fi

mkdir -p "$pages/_posts"
for post in "${posts[@]}"; do
    cp -- "$staging/${post##*/}" "$pages/$post"
done
git -C "$pages" add -- "${posts[@]}"
git -C "$pages" -c user.name='github-actions[bot]' \
    -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
    commit --quiet -m "Basic digest $day (AI unavailable)"
# A concurrent publisher advances gh-pages and prevents this non-forced push.
git -C "$pages" push origin HEAD:refs/heads/gh-pages
