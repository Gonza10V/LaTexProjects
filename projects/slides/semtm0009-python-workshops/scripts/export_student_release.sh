#!/bin/sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
project_dir=$(dirname -- "$script_dir")
destination="$project_dir/build/student-release"
staging="$project_dir/build/student-release-staging"
manifest="$project_dir/release/student-files.txt"

rm -rf "$staging"
mkdir -p "$staging"
while IFS= read -r relative_path; do
  [ -n "$relative_path" ] || continue
  source_path="$project_dir/$relative_path"
  [ -f "$source_path" ] || {
    echo "error: allow-listed file is missing: $relative_path" >&2
    exit 1
  }
  target_path="$staging/$relative_path"
  mkdir -p "$(dirname -- "$target_path")"
  cp "$source_path" "$target_path"
done < "$manifest"

if find "$staging" -type f | grep -E '/instructor/|solution|toggle-phase-portrait' >/dev/null; then
  echo "error: instructor-only content entered the student release" >&2
  exit 1
fi

rm -rf "$destination"
mv "$staging" "$destination"
echo "student release written to $destination"
