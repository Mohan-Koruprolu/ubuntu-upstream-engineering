#!/usr/bin/env bash
set -euo pipefail
# Build two local synthetic Debian binary packages; extract rather than install.
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for version in 1.0-1 1.0-2; do
  pkg="$work/pkg-$version"
  mkdir -p "$pkg/DEBIAN" "$pkg/usr/bin"
  cat > "$pkg/DEBIAN/control" <<EOF
Package: flag-parser-lab
Version: $version
Architecture: all
Maintainer: Local Lab <lab@example.invalid>
Description: Synthetic regression packaging example
EOF
  if [ "$version" = 1.0-1 ]; then
    printf '%s\n' '#!/usr/bin/env python3' 'import sys' 'print(bool(sys.argv[1]))' > "$pkg/usr/bin/flag-parser-lab"
  else
    printf '%s\n' '#!/usr/bin/env python3' 'import sys' 'print(sys.argv[1].strip().lower() in ("true","yes","1"))' > "$pkg/usr/bin/flag-parser-lab"
  fi
  chmod 755 "$pkg/usr/bin/flag-parser-lab"
  dpkg-deb --build --root-owner-group "$pkg" "$work/$version.deb"
  dpkg-deb -x "$work/$version.deb" "$work/extracted-$version"
  dpkg-deb -f "$work/$version.deb" Package Version
done
old="$work/extracted-1.0-1/usr/bin/flag-parser-lab"
new="$work/extracted-1.0-2/usr/bin/flag-parser-lab"
test "$("$old" false)" = True
test "$("$new" false)" = False
test "$("$new" yes)" = True
echo "Verified synthetic package regression before and after."
