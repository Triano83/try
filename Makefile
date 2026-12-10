
PY ?= $(shell python3 -c "import sys; print(sys.executable)")
CONFIG ?= config.json

install:
	$(PY) -m pip install -r requirements.txt

run:
	$(PY) pac-man.py $(CONFIG)

debug:
	$(PY) -m pdb pac-man.py $(CONFIG)

clean:
	find pacman_game tests -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf __pycache__
	rm -rf .mypy_cache .pytest_cache build dist

lint:
	$(PY) -m flake8 .
	$(PY) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(PY) -m flake8 .
	$(PY) -m mypy . --strict

test:
	$(PY) -m pytest -q

package:
	$(PY) -m pip install --user pyinstaller
	$(PY) build.py

.PHONY: install run debug clean lint lint-strict test package

