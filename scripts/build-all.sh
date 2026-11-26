#!/bin/sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo_root=$(dirname -- "$script_dir")

tectonic_runner="$repo_root/scripts/tectonic.sh"
"$tectonic_runner" --version >/dev/null

if ! command -v tectonic-biber >/dev/null 2>&1 &&
   ! command -v biber >/dev/null 2>&1; then
  echo "error: Biber 2.17 is not installed or not on PATH" >&2
  echo "environment installation or update requires explicit user approval; see AGENTS.md" >&2
  exit 127
fi

manifest_list=$(find "$repo_root/templates" "$repo_root/projects" \
  -type f -name Tectonic.toml -print | sort)

if [ -z "$manifest_list" ]; then
  echo "error: no Tectonic workspaces found" >&2
  exit 1
fi

for manifest_path in $manifest_list; do
  document_dir=$(dirname -- "$manifest_path")
  echo "building: $document_dir"
  (cd "$document_dir" && "$tectonic_runner" -X build --keep-logs)
done
