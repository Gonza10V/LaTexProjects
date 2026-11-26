#!/bin/sh
set -eu

if [ "$#" -eq 0 ]; then
  script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
  repo_root=$(dirname -- "$script_dir")
  project_list=$(find "$repo_root/templates" "$repo_root/projects" \
    -type f -name Tectonic.toml -exec dirname {} \; | sort)
  if [ -z "$project_list" ]; then
    echo "error: no Tectonic workspaces found" >&2
    exit 1
  fi
  # Project names are constrained to lower-case kebab case, and the repository
  # root does not contain spaces, so converting this newline list to arguments
  # is safe for the supported layout.
  set -- $project_list
fi

check_failed=0

for project_dir in "$@"; do
  if [ ! -d "$project_dir" ]; then
    echo "error: directory does not exist: $project_dir" >&2
    check_failed=1
    continue
  fi

  log_list=$(find "$project_dir/build" -type f -name '*.log' -print 2>/dev/null || true)
  if [ -z "$log_list" ]; then
    echo "error: no LaTeX log found below $project_dir/build" >&2
    check_failed=1
    continue
  fi

  for log_file in $log_list; do
    if grep -E -i \
      'undefined citations|undefined references|citation .+ undefined|reference .+ undefined|there were undefined|please \(re\)run biber' \
      "$log_file" >/dev/null; then
      echo "error: unresolved LaTeX diagnostics in $log_file" >&2
      grep -E -i \
        'undefined citations|undefined references|citation .+ undefined|reference .+ undefined|there were undefined|please \(re\)run biber' \
        "$log_file" >&2 || true
      check_failed=1
    fi
  done
done

exit "$check_failed"
