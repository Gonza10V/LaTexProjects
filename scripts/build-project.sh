#!/bin/sh
set -eu

if [ "$#" -lt 2 ] || [ "$#" -gt 3 ]; then
  echo "usage: $0 paper|slides project-name [build|clean]" >&2
  exit 2
fi

project_kind=$1
project_name=$2
build_action=${3:-build}
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo_root=$(dirname -- "$script_dir")

case "$project_name" in
  ''|*[!a-z0-9_-]*|[-_]*|*[-_])
    echo "error: NAME must be a safe lower-case project directory name" >&2
    exit 2
    ;;
esac

case "$project_kind" in
  paper) project_dir="$repo_root/projects/papers/$project_name" ;;
  slides) project_dir="$repo_root/projects/slides/$project_name" ;;
  *)
    echo "error: project type must be 'paper' or 'slides'" >&2
    exit 2
    ;;
esac

if [ ! -f "$project_dir/Tectonic.toml" ]; then
  echo "error: no Tectonic project found at $project_dir" >&2
  exit 1
fi

case "$project_name" in
  *_*)
    echo "warning: building legacy underscore project '$project_name'; new projects must use lower-case kebab case" >&2
    ;;
esac

tectonic_runner="$repo_root/scripts/tectonic.sh"
"$tectonic_runner" --version >/dev/null

if grep -R -E '\\(usepackage(\[[^]]*\])?\{biblatex\}|addbibresource\{)' \
     "$project_dir/src" >/dev/null 2>&1 &&
   ! command -v tectonic-biber >/dev/null 2>&1 &&
   ! command -v biber >/dev/null 2>&1; then
  echo "error: this project uses biblatex, but Biber 2.17 is not installed or not on PATH" >&2
  echo "environment installation or update requires explicit user approval; see AGENTS.md" >&2
  exit 127
fi

case "$build_action" in
  build)
    (cd "$project_dir" && "$tectonic_runner" -X build --keep-logs)
    ;;
  clean)
    (cd "$project_dir" && "$tectonic_runner" -X clean)
    ;;
  *)
    echo "error: action must be 'build' or 'clean'" >&2
    exit 2
    ;;
esac
