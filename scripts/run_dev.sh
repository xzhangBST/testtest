#!/usr/bin/env bash

set -euo pipefail

export PYTHONPATH="${PYTHONPATH:-.}"

if [[ -f ".env" ]]; then
  # `--env-file` uses python-dotenv under the hood
  uvicorn app.main:app --reload --env-file .env --host 0.0.0.0 --port 8000
else
  uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
fi

