.PHONY: help prepare validate status evidence test

help:
	@echo 'status   Show evidence state'
	@echo 'evidence Verify resume claim gate'
	@echo 'test     Run local asset tests'
	@echo 'validate Save a local CLI and asset receipt'

status:
	@python3 scripts/evidence_gate.py

evidence:
	@python3 scripts/evidence_gate.py

test:
	@python3 -m unittest discover -s tests -v

prepare:
	@python3 scripts/prepare_deployment.py

validate: prepare test
	@python3 scripts/validate_assets.py
