#!/usr/bin/env bash
set -e

if [ -f ".env" ]; then
  export $(grep -v '^#' .env | xargs)
fi

echo "Initializing Superset..."

superset db upgrade

superset fab list-users | grep -q "${SUPERSET_ADMIN_USERNAME}" || \
  superset fab create-admin \
    --username "${SUPERSET_ADMIN_USERNAME}" \
    --password "${SUPERSET_ADMIN_PASSWORD}" \
    --firstname "${SUPERSET_ADMIN_FIRST_NAME}" \
    --lastname "${SUPERSET_ADMIN_LAST_NAME}" \
    --email "${SUPERSET_ADMIN_EMAIL}"

superset init

echo "Starting Superset web server..."
exec superset run --host 0.0.0.0 --port 8088
