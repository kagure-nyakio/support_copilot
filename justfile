set working-directory := 'backend'
set dotenv-load

default:
    @just --list

up:
    docker compose --env-file ../.env -f ../docker-compose.yml up -d --wait

down:
    docker compose --env-file ../.env -f ../docker-compose.yml down

db-check: up
    docker compose --env-file ../.env -f ../docker-compose.yml exec -T db psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "SELECT count(*) AS sample_count FROM sample_items;"
install:
    uv sync

format:
    uv run ruff check --fix .
    uv run ruff format .

lint:
    uv run ruff check .
    uv run ruff format --check .

typecheck:
    uv run mypy app/

# --- App Execution & Testing ---
ingest: up
    uv run python -m app.ingest_sample

test: up
    uv run pytest -v

verify: lint ingest db-check test
