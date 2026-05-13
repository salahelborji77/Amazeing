ENV_FILE = env
PYTHON = $(ENV_FILE)/bin/python3
PIP = $(ENV_FILE)/bin/pip
CONFIG = config.txt
EXCLUDE=--exclude=$(ENV_FILE),.git,__pycache__,.mypy_cache

install:
	@if [ -d "$(ENV_FILE)" ]; then \
		echo "already exist, run clean rule"; \
	else \
		python3 -m venv $(ENV_FILE); \
		$(PIP) install -e .; \
		$(PIP) install flake8 mypy; \
	fi

run:
	@if [ -d "$(ENV_FILE)" ]; then \
		$(PYTHON) a_maze_ing.py $(CONFIG); \
	else \
		echo "please run install first"; \
	fi   

debug:
	@if [ -d "$(ENV_FILE)" ]; then \
		$(PYTHON) -m pdb a_maze_ing.py $(CONFIG); \
	else \
		echo "please run install first"; \
	fi

clean:
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2> /dev/null
	@find . -type d -name ".mypy_cache" -exec rm -rf {} + 2> /dev/null
	@rm -rf $(ENV_FILE)
	@rm -rf maze.txt 2> /dev/null
	@rm -rf ./dist

lint:
	@if [ -d "$(ENV_FILE)" ]; then \
		$(PYTHON) -m flake8 . $(EXCLUDE); \
		$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs $(EXCLUDE) ; \
	else \
		echo "please run install" ; \
	fi
