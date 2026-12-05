# Usar Python oficial (slim para reducir peso)
FROM python:3.10-slim

# Variables de entorno para Python (evita archivos .pyc y buffer de salida)
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Directorio de trabajo
WORKDIR /app

# Copiar requirements e instalar
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código del proyecto
COPY . .

# Exponer el puerto
EXPOSE 8000

# Comando para iniciar la aplicación corriendo primero las migraciones
ENV DJANGO_SETTINGS_MODULE=core.settings
CMD ["sh", "-c", "python manage.py migrate && gunicorn core.wsgi:application --bind 0.0.0.0:10000"]