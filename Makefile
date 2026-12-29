VENV = uv run


# Formatters
format: black taplo

black:
	$(VENV) ruff format .

taplo:
	$(VENV) taplo format .


# Linters
lint: ruff mypy

mypy:
	$(VENV) mypy .

ruff:
	$(VENV) ruff check .


# Tests
test: unit-tests integration-tests

integration-tests:
	$(VENV) pytest tests/integration/

unit-tests:
	$(VENV) pytest tests/unit/
