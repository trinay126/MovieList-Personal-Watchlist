.PHONY: dev test lint

dev:
	uvicorn app.main:app --reload

test:
	pytest -q --cov=app --cov-report=term-missing

lint:
	ruff check app tests
