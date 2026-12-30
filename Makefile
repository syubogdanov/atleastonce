VENV = uv run


all: format lint test

# Formatters
format:
	$(VENV) ruff format .
	$(VENV) taplo format pyproject.toml


# Linters
lint:
	$(VENV) ruff check .
	$(VENV) taplo check pyproject.toml
	$(VENV) mypy .


# Tests
test: unit-tests integration-tests

integration-tests:
	$(VENV) pytest tests/integration/

unit-tests:
	$(VENV) pytest tests/unit/
