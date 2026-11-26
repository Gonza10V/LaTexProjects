#!/bin/sh
set -eu

project_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)

if [ "${1:-}" != "--user-approved" ]; then
  echo "error: creating or synchronizing .venv requires explicit user approval" >&2
  echo "after approval, run: ./scripts/sync-python-env.sh --user-approved" >&2
  exit 2
fi

cache_root="$project_dir/.tools"
mkdir -p "$cache_root/uv-cache" "$cache_root/matplotlib-cache"
cd "$project_dir"
exec env UV_CACHE_DIR="$cache_root/uv-cache" \
  MPLCONFIGDIR="$cache_root/matplotlib-cache" \
  uv sync --frozen --extra dev
