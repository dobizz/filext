.PHONY: all help sync lint format test coverage build pre-commit clean

all: lint test build

help:
	@printf '%s\n' \
	  'sync        Install the project and development dependencies' \
	  'lint        Run Ruff lint and format checks' \
	  'format      Apply Ruff lint fixes and formatting' \
	  'test        Run the test suite' \
	  'coverage    Run tests with coverage reporting' \
	  'build       Build source and wheel distributions' \
	  'pre-commit  Run all pre-commit hooks on the repository' \
	  'clean       Remove generated build and test artifacts' \
	  'all         Run lint, tests, and build (default CI check)'

sync:
	uv sync

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff check --fix .
	uv run ruff format .

test:
	uv run pytest

coverage:
	uv run coverage run -m pytest
	uv run coverage report

build:
	uv build

pre-commit:
	uv run pre-commit run --all-files

clean:
	rm -rf build dist *.egg-info .coverage htmlcov .pytest_cache
