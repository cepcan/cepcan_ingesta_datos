set dotenv-load

default:
    @just --list

serve:
  @echo "Starting server with database $DATABASE_ADDRESS on port $SERVER_PORT"

[working-directory: 'cepcan']
compile:
  uv run dbt compile
  cp target/manifest.json .

[working-directory: 'cepcan']
doc-generate:
  uv run dbt docs generate

