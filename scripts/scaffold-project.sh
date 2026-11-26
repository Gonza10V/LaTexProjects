#!/bin/sh
set -eu

if [ "$#" -ne 2 ]; then
  echo "usage: $0 paper|slides project-name" >&2
  exit 2
fi

project_kind=$1
project_name=$2
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo_root=$(dirname -- "$script_dir")

case "$project_name" in
  ''|*[!a-z0-9-]*|-*|*-|*--*)
    echo "error: NAME must be lower-case kebab case (for example, model-validation)" >&2
    exit 2
    ;;
esac

case "$project_kind" in
  paper)
    template_dir="$repo_root/templates/papers/base"
    destination_dir="$repo_root/projects/papers/$project_name"
    ;;
  slides)
    template_dir="$repo_root/templates/slides/base"
    destination_dir="$repo_root/projects/slides/$project_name"
    ;;
  *)
    echo "error: project type must be 'paper' or 'slides'" >&2
    exit 2
    ;;
esac

if [ -e "$destination_dir" ]; then
  echo "error: destination already exists: $destination_dir" >&2
  exit 1
fi

mkdir "$destination_dir"
# Archive-copy the template while excluding local generated output. Canonical
# templates may have been compiled before scaffolding, but a new project must
# always begin from source only.
(cd "$template_dir" && tar --exclude='./build' -cf - .) |
  (cd "$destination_dir" && tar -xf -)

echo "created ${project_kind} project: $destination_dir"
echo "build it with: make ${project_kind} NAME=$project_name"
