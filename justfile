set dotenv-load

mod backend 'backend'
# mod frontend 'frontend'

default:
    @just --list

# --- infrastructure ---
up:
    docker compose --env-file .env -f docker-compose.yml up -d --wait

down:
    docker compose --env-file .env -f docker-compose.yml down

db-check: up
    docker compose --env-file .env -f docker-compose.yml exec -T db psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "SELECT count(*) AS sample_count FROM sample_items;"

# --- Full Repo Pipelines ---
ci: backend::ci

verify: up backend::ingest db-check backend::ci
