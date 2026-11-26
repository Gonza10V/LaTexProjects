SHELL := /bin/sh

.PHONY: help require-name require-toolchain install-tectonic new-paper new-slides paper slides templates all check clean

help:
	@echo "DRAGGON Lab LaTeX commands"
	@echo "  make install-tectonic USER_APPROVED=yes  # only after explicit user approval"
	@echo "  make new-paper NAME=my-paper"
	@echo "  make new-slides NAME=my-talk"
	@echo "  make paper NAME=my-paper"
	@echo "  make slides NAME=my-talk"
	@echo "  make templates"
	@echo "  make all"
	@echo "  make check"
	@echo "  make clean TYPE=paper|slides NAME=project-name"

require-name:
	@test -n "$(NAME)" || { echo "error: NAME is required" >&2; exit 2; }

require-toolchain:
	@./scripts/tectonic.sh --version >/dev/null
	@command -v tectonic-biber >/dev/null 2>&1 || command -v biber >/dev/null 2>&1 || { echo "error: Biber 2.17 is not installed or not on PATH; ask before installing or updating it (see AGENTS.md)" >&2; exit 127; }

install-tectonic:
	@test "$(USER_APPROVED)" = "yes" || { echo "error: explicit user approval is required; rerun only after approval with USER_APPROVED=yes" >&2; exit 2; }
	@./scripts/install-tectonic.sh --user-approved

new-paper: require-name require-toolchain
	@./scripts/scaffold-project.sh paper "$(NAME)"
	@./scripts/build-project.sh paper "$(NAME)"

new-slides: require-name require-toolchain
	@./scripts/scaffold-project.sh slides "$(NAME)"
	@./scripts/build-project.sh slides "$(NAME)"

paper: require-name
	@./scripts/build-project.sh paper "$(NAME)"

slides: require-name
	@./scripts/build-project.sh slides "$(NAME)"

templates:
	@cd templates/papers/base && ../../../scripts/tectonic.sh -X build --keep-logs
	@cd templates/slides/base && ../../../scripts/tectonic.sh -X build --keep-logs

all:
	@./scripts/build-all.sh

check: all
	@./scripts/check-latex-log.sh

clean: require-name
	@test "$(TYPE)" = "paper" -o "$(TYPE)" = "slides" || { echo "error: TYPE must be paper or slides" >&2; exit 2; }
	@./scripts/build-project.sh "$(TYPE)" "$(NAME)" clean
