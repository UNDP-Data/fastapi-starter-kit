install:
	pip install --upgrade pip && pip install -r requirements-dev.txt
lint:
	pylint app
format:
	isort . --profile black --multi-line 3 && black .
test:
	pytest tests
run:
	uvicorn app.main:app --reload
