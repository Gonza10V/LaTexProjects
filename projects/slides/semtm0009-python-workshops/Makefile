.PHONY: install-tectonic slides

install-tectonic:
	@test "$(USER_APPROVED)" = "yes" || { echo "error: explicit user approval is required; rerun only after approval with USER_APPROVED=yes" >&2; exit 2; }
	@./scripts/install-tectonic.sh --user-approved

slides:
	@./scripts/build-slides.sh
