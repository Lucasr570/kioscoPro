#!/usr/bin/env bash
# Script de arranque para Render.
# El plan free usa disco efímero: en cada arranque se recrea la base SQLite,
# por eso se aplican migraciones y se siembran los datos demo.
set -o errexit

cd "$(dirname "$0")"

python manage.py migrate --noinput
python manage.py seed_demo

exec gunicorn core.wsgi:application \
  --workers 1 \
  --threads 4 \
  --timeout 120 \
  --access-logfile - \
  --error-logfile -
