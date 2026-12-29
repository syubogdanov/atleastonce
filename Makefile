VENV = uv run


# Formatters
format:
	$(VENV) ruff format .
	$(VENV) taplo format .


# Linters
lint:
	$(VENV) ruff check .
	$(VENV) taplo check .
	$(VENV) mypy .


# Tests
test: unit-tests integration-tests

integration-tests:
	$(VENV) pytest tests/integration/

unit-tests:
	$(VENV) pytest tests/unit/
