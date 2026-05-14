ensure-docker-compose:
	@if [ -z "$$(docker compose ps --status running --services 2>/dev/null)" ]; then \
		docker compose up -d; \
	fi

dev: ensure-docker-compose
	cd backend && poetry run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
	
worker: ensure-docker-compose
	cd backend && poetry run python -m app.worker.worker_main