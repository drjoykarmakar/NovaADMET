SHELL := /bin/bash

.PHONY: install test lint api train demo docker-up docker-down check zip

install:
	python -m pip install -e '.[dev]'

test:
	pytest

lint:
	ruff check .

api:
	uvicorn admet_api.main:app --reload --app-dir apps/api/src

train:
	python scripts/train_baselines.py --config configs/endpoints.yaml

demo:
	python scripts/demo_prediction.py

docker-up:
	docker compose up --build

docker-down:
	docker compose down -v

check:
	python scripts/check_repo.py
	pytest

zip:
	cd .. && zip -r admet-platform.zip admet-platform -x '*/.git/*' '*/.venv/*' '*/__pycache__/*'
