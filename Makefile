.PHONY: help start stop restart status logs health setup format lint test test-cov clean

# Default target
help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

seed:
	python -m app.db.seed
seed2:
	uv run python app.db.seed.py

migrations:
	alembic revision --autogenerate -m "auto-migration"
migrate:
	alembic upgrade head
runserver:
	uvicorn main:app --host 0.0.0.0 --port 8000 --reload
flush:
	alembic downgrade base
	alembic upgrade head
