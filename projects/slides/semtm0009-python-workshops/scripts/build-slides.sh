#!/bin/sh
set -eu

project_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$project_dir"

attempt=1
while :; do
  if "$project_dir/scripts/tectonic.sh" -X build --keep-logs; then
    exit 0
  fi
  [ "$attempt" -ge 4 ] && exit 1
  delay=$((attempt * 10))
  echo "Tectonic build failed; retrying in ${delay}s (attempt $attempt/4)" >&2
  sleep "$delay"
  attempt=$((attempt + 1))
done
