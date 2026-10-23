.PHONY: install test lint format format-check typecheck validate check ci status task-context

install:
	python -m pip install -e ".[dev]"

test:
	python -m pytest

lint:
	python -m ruff check .

format:
	python -m ruff format .

format-check:
	python -m ruff format --check .

typecheck:
	python -m mypy src scripts

validate:
	python scripts/validate_project.py

check:
	python scripts/quality_gate.py --mode repo --strict-tools

ci: check

status:
	python scripts/project_status.py

task-context:
	python scripts/task_context.py $(TASK)
