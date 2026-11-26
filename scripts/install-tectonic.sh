#!/bin/sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo_root=$(dirname -- "$script_dir")
version=$(tr -d '[:space:]' < "$repo_root/tools/tectonic/VERSION")
system=$(uname -s)
machine=$(uname -m)

case "$system/$machine" in
  Darwin/x86_64) target=x86_64-apple-darwin ;;
  Darwin/arm64) target=aarch64-apple-darwin ;;
  Linux/x86_64) target=x86_64-unknown-linux-gnu ;;
  Linux/aarch64) target=aarch64-unknown-linux-gnu ;;
  *) echo "error: unsupported platform for pinned Tectonic: $system/$machine" >&2; exit 2 ;;
esac

tool_root="$repo_root/.tools/tectonic/$version/$target"
binary="$tool_root/tectonic"
if [ -x "$binary" ] && "$binary" --version 2>/dev/null | grep "$version" >/dev/null; then
  "$binary" --version
  exit 0
fi

if [ "${1:-}" != "--user-approved" ]; then
  echo "error: installing or repairing the local Tectonic environment requires explicit user approval" >&2
  echo "after approval, run: make install-tectonic USER_APPROVED=yes" >&2
  exit 2
fi

archive="tectonic-$version-$target.tar.gz"
checksum_file="$repo_root/tools/tectonic/SHA256SUMS"
expected=$(awk -v name="$archive" '$2 == name { print $1 }' "$checksum_file")
if [ -z "$expected" ]; then
  echo "error: no reviewed SHA-256 is pinned for $archive" >&2
  echo "adding a platform checksum is a toolchain update and requires separate user approval" >&2
  exit 2
fi

url="https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%40$version/$archive"
temporary=$(mktemp -d)
trap 'rm -rf "$temporary"' EXIT HUP INT TERM

echo "downloading approved Tectonic $version for $target"
curl --fail --location --retry 3 --output "$temporary/$archive" "$url"
actual=$(shasum -a 256 "$temporary/$archive" | awk '{ print $1 }')
if [ "$actual" != "$expected" ]; then
  echo "error: checksum mismatch for $archive" >&2
  exit 1
fi

tar -xzf "$temporary/$archive" -C "$temporary"
candidate=$(find "$temporary" -type f -name tectonic -perm -u+x | sed -n '1p')
[ -n "$candidate" ] || { echo "error: archive did not contain a Tectonic executable" >&2; exit 1; }
mkdir -p "$tool_root"
cp "$candidate" "$binary"
chmod 755 "$binary"
"$binary" --version
