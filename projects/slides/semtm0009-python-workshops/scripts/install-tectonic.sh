#!/bin/sh
set -eu

project_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
repo_root=$(CDPATH= cd -- "$project_dir/../../.." && pwd)

exec "$repo_root/scripts/install-tectonic.sh" "$@"
