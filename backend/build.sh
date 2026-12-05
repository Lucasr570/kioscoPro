#!/usr/bin/env bash
# Exit on error
set -o errexit

# Ejecutar siempre desde el directorio del backend, sin importar el CWD.
cd "$(dirname "$0")"

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate --noinput
