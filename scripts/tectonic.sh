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
  *) echo "error: unsupported Tectonic platform: $system/$machine" >&2; exit 2 ;;
esac

binary="$repo_root/.tools/tectonic/$version/$target/tectonic"
cache_dir="$repo_root/.tools/tectonic-cache"

# Compatibility bridge for the validated environment that predated the root
# harness. This is read-only reuse; new installs always go to root .tools/.
legacy_root="$repo_root/projects/slides/semtm0009-python-workshops/.tools"
legacy_binary="$legacy_root/tectonic/$version/$target/tectonic"
if [ ! -x "$binary" ] && [ -x "$legacy_binary" ]; then
  binary=$legacy_binary
fi

# The last validated paper build populated a complete pinned-bundle cache in
# this host-local temporary path. Prefer it when present so sandboxed agents do
# not need network access. It is only a compatibility bridge; a fresh host will
# fall through to the repository-local cache.
validated_cache=/private/tmp/tectonic-vcc-cache
if [ -d "$validated_cache/bundles" ]; then
  cache_dir=$validated_cache
elif [ -d "$legacy_root/tectonic-cache/bundles" ]; then
  cache_dir="$legacy_root/tectonic-cache"
fi

if [ ! -x "$binary" ]; then
  echo "error: pinned Tectonic $version is not available for $target" >&2
  echo "do not install or update it automatically" >&2
  echo "ask the user for approval, then run: make install-tectonic USER_APPROVED=yes" >&2
  exit 127
fi

actual_version=$("$binary" --version 2>/dev/null || true)
case "$actual_version" in
  *"$version"*) ;;
  *)
    echo "error: Tectonic version mismatch: expected $version, got ${actual_version:-unreadable}" >&2
    echo "ask the user before repairing or updating the environment" >&2
    exit 1
    ;;
esac

exec env SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1786060800}" \
  TECTONIC_CACHE_DIR="${TECTONIC_CACHE_DIR:-$cache_dir}" "$binary" "$@"
