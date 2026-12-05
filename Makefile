init:
	curl -fsSL https://raw.githubusercontent.com/InsonusK/go-ai-skill-manager/master/scripts/install.sh | sh
	aism sync

ai-skill-sync:
	aism sync

# Copies the shared conformance scenarios of library/architecture/implementation/service/spec into
# every stack skill that runs them (see library/architecture/test/check-conformance.sh).
conformance-sync:
	bash ./library/architecture/test/check-conformance.sh --sync

test-lib:
	bash ./test/test.sh

.PHONY: git-prune
git-prune:
	python3 tools/cleanup-merged-branches.py
