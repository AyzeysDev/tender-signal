#!/usr/bin/env bash
# Guards against accidentally publishing private planning material.
# docs/ and plans/ must exist locally for context but must never be
# tracked by git (see CONTRIBUTING.md "Documentation discipline").
set -euo pipefail

repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"

failed=0

for dir in docs plans; do
  if git ls-files --error-unmatch "$dir" >/dev/null 2>&1; then
    echo "ERROR: '$dir/' contains tracked files but must be gitignored private material." >&2
    failed=1
  fi
done

if ! grep -qE '^docs/$' .gitignore || ! grep -qE '^plans/$' .gitignore; then
  echo "ERROR: .gitignore must contain both 'docs/' and 'plans/'." >&2
  failed=1
fi

if [ "$failed" -eq 0 ]; then
  echo "OK: docs/ and plans/ are gitignored and untracked."
fi

exit "$failed"
