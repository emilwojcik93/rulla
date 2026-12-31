#!/bin/bash
# publish.sh PACKAGE_DIR PRE: writes spappstore.json for the release $GITHUB_REF_NAME and pushes it. A pre-release goes only to the
# branch beta (made from main if it is not there). Another release goes to main, and to beta if there is one.
# Needs: REPO_NAME, SUMMARY, GITHUB_REPOSITORY, GITHUB_REF_NAME, RUNNER_TEMP.
set -euo pipefail
main() {                                                  # all read before a checkout can change this file
  pkg=$1 pre=$2
  vbf=$(cd "$pkg" && echo *.vbf)
  conf=()
  for f in "$pkg"/*.conf; do conf+=(--conf "$f"); done
  git fetch -q origin main
  git show FETCH_HEAD:ci/index.py > "$RUNNER_TEMP/index.py"
  main_at=$(git rev-parse FETCH_HEAD)
  beta_at=""
  if git ls-remote --exit-code --heads origin beta > /dev/null; then
    git fetch -q origin beta
    beta_at=$(git rev-parse FETCH_HEAD)
  fi
  if [ "$pre" != true ]; then write main "$main_at"; fi
  if [ -n "$beta_at" ]; then
    write beta "$beta_at"
  elif [ "$pre" = true ]; then
    write beta "$main_at"
  fi
}
write() {                                                 # branch, the commit to build on
  git checkout -q -f -B "$1" "$2"
  if [ "$1" = beta ]; then git checkout -q "$main_at" -- README.md CHANGELOG.md icon.png; fi      # the page of the app
  if ! python3 -I "$RUNNER_TEMP/index.py" "$pkg/$vbf" "${conf[@]}" --repo-name "$REPO_NAME" --summary "$SUMMARY" \
      --url "https://github.com/$GITHUB_REPOSITORY/releases/download/$GITHUB_REF_NAME/$vbf"; then
    if [ "$1" = beta ] && [ "$pre" != true ]; then echo "beta has a higher version: it stays"; return 0; fi
    exit 1
  fi
  git add spappstore.json README.md CHANGELOG.md icon.png
  git diff --cached --quiet && return 0
  git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" commit -q -m "index: $GITHUB_REF_NAME"
  git push -q origin "HEAD:$1"
}
main "$@"
