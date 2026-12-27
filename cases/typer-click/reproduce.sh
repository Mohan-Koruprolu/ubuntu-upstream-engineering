#!/usr/bin/env bash
set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cat > "$work/demo.py" <<'PY'
import typer
def main(name: str):
    print(name)
if __name__ == "__main__":
    typer.run(main)
PY
for version in 0.15.3 0.16.0; do
  python3 -m venv "$work/$version"
  py="$work/$version/bin/python"
  "$py" -m pip install --disable-pip-version-check "typer==$version" "click==8.2.0" "rich==14.0.0"
  "$py" -m pip freeze
  if [ "$version" = 0.15.3 ]; then
    if "$py" "$work/demo.py" --help > "$work/before.log" 2>&1; then
      echo "Expected old version to fail" >&2; exit 1
    fi
    cat "$work/before.log"
    grep -q 'make_metavar' "$work/before.log"
    grep -q 'TypeError' "$work/before.log"
  else
    "$py" "$work/demo.py" --help
    test "$("$py" "$work/demo.py" Ada)" = Ada
  fi
done
echo "Verified published Typer/Click compatibility regression"
