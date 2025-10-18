.PHONY: help install dev build deploy deploy-prod clean test lint format local poetry-install

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

poetry-install: ## Install Poetry (if not installed)
	@which poetry > /dev/null || (echo "Installing Poetry..." && curl -sSL https://install.python-poetry.org | python3 -)

install: poetry-install ## Install dependencies with Poetry
	poetry install --no-dev

dev: poetry-install ## Install all dependencies including dev tools
	poetry install

build: ## Build SAM application
	sam build

validate: ## Validate SAM template
	sam validate --lint

deploy: build ## Deploy to development environment
	sam deploy --config-env default

deploy-staging: build ## Deploy to staging environment
	sam deploy --config-env staging

deploy-prod: build ## Deploy to production environment
	sam deploy --config-env production

local: ## Run API locally with SAM
	sam build && sam local start-api --port 3000

local-uvicorn: ## Run API locally with uvicorn
	poetry run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test: ## Run all tests
	poetry run pytest -v

test-unit: ## Run unit tests only (ISO 29119 - Component Testing)
	poetry run pytest -m unit -v

test-integration: ## Run integration tests (ISO 29119 - Integration Testing)
	poetry run pytest -m integration -v

test-system: ## Run system tests (ISO 29119 - System Testing)
	poetry run pytest -m system -v

test-acceptance: ## Run acceptance tests (ISO 29119 - Acceptance Testing)
	poetry run pytest -m acceptance -v

test-cov: ## Run tests with coverage report
	poetry run pytest --cov=app --cov-report=html --cov-report=term --cov-report=xml

test-parallel: ## Run tests in parallel
	poetry run pytest -n auto

lint: ## Run all linters
	poetry run flake8 app/
	poetry run mypy app/
	poetry run pylint app/

format: ## Format code with black and isort
	poetry run black app/
	poetry run isort app/

format-check: ## Check code formatting without modifying
	poetry run black --check app/
	poetry run isort --check-only app/

security-check: ## Run security checks with bandit
	poetry run bandit -r app/ -c pyproject.toml

pre-commit-install: ## Install pre-commit hooks
	poetry run pre-commit install

pre-commit-run: ## Run pre-commit on all files
	poetry run pre-commit run --all-files

logs: ## Tail Lambda logs
	sam logs -n SkyDataAPIFunction --stack-name sky-data-api --tail

clean: ## Clean build artifacts
	rm -rf .aws-sam
	rm -rf htmlcov
	rm -rf .pytest_cache
	rm -rf .coverage
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

delete: ## Delete CloudFormation stack
	sam delete --stack-name sky-data-api

invoke-local: ## Invoke Lambda function locally
	sam build && sam local invoke SkyDataAPIFunction

sync: ## Sync code changes to Lambda (faster than full deploy)
	sam sync --watch --stack-name sky-data-api
