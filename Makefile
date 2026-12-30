.DEFAULT_GOAL := help
SHELL = bash

.PHONY: help
help: ## show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'


.PHONY: lint
lint: ## format and lint the code
	uv run ruff format .
	uv run ruff check --fix .


.PHONY: test
test: ## run the tests and update the coverage in the README
	uv run pytest --cov-report=term-missing --cov-report=xml --cov=src/credit_risk_modelling/ tests/test_credit_risk_modelling/
	uv run python scripts/generate_coverage_section.py

.PHONY: webapp
webapp: ## start the web app
	uv run streamlit run src/credit_risk_modelling/app.py
