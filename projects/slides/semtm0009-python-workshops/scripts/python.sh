#!/bin/sh
set -eu

project_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cache_root="$project_dir/.tools"
mkdir -p "$cache_root/uv-cache" "$cache_root/matplotlib-cache"
cd "$project_dir"

exec env UV_CACHE_DIR="$cache_root/uv-cache" \
  MPLCONFIGDIR="$cache_root/matplotlib-cache" \
  uv run --no-sync python "$@"
