#!/bin/sh
# Run whatever checks are available before pushing, so review has less to flag.
# Every step is optional: a missing tool is skipped, not an error.
set -u

fail=0

run() {
  name=$1
  shift
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "skip  $name (not installed)"
    return 0
  fi
  if "$@" >/tmp/precheck.$$ 2>&1; then
    echo "ok    $name"
  else
    echo "FAIL  $name"
    sed 's/^/      /' /tmp/precheck.$$
    fail=1
  fi
  rm -f /tmp/precheck.$$
}

for f in *.py; do
  [ -e "$f" ] || continue
  run "python syntax $f" python3 -m py_compile "$f"
done

for f in *.sh; do
  [ -e "$f" ] || continue
  run "shell syntax $f" sh -n "$f"
done

for f in *.js; do
  [ -e "$f" ] || continue
  run "node syntax $f" node --check "$f"
done

[ -f package.json ] && run "manifest json" node -e 'JSON.parse(require("fs").readFileSync("package.json","utf8"))'

if [ "$fail" -eq 0 ]; then
  echo "all checks passed"
else
  echo "some checks failed"
fi

exit "$fail"
