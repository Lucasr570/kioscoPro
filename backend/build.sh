#!/usr/bin/env bash
# Exit on error
set -o errexit

# Ejecutar siempre desde el directorio del backend, sin importar el CWD.
cd "$(dirname "$0")"

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate --noinput

# Sembrar la demo también en el build: la imagen de Render queda con la base
# SQLite creada y con datos, por si el servicio se reinicia sin ejecutar start.sh.
python manage.py seed_demo
