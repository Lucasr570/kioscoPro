# KioscoPro

Sistema de gestión de ventas e inventario (POS) para pequeños y medianos comercios. Construido con **React** en el frontend y **Django REST Framework** en el backend, con autenticación JWT y aislamiento de datos por usuario.

## Demo

- **Aplicación:** https://kiosco-frontend.onrender.com
- **Usuario:** `demo`
- **Contraseña:** `Demo2026!`

> El plan gratuito de Render duerme el servicio tras un período de inactividad. El primer acceso puede tardar ~50 segundos en despertar.
>
> La demo usa **SQLite sobre disco efímero**: los datos se regeneran automáticamente en cada arranque. Los cambios que hagas son solo para probar y no persisten.

## Funcionalidades

- Punto de venta (POS) con escaneo de códigos de barras
- Gestión de inventario con control de stock y alertas de stock mínimo
- Clientes con cuenta corriente y abonos
- Proveedores
- Registro de egresos por categoría
- Historial de ventas con filtros por fecha
- Dashboard analítico con gráficos
- Reportes con exportación CSV
- Tickets de venta
- Autenticación JWT con refresh tokens
- Diseño responsive (mobile-first)

## Stack

| Capa | Tecnología |
|------|------------|
| Frontend | React 18, Tailwind CSS 3, Lucide, Recharts, Day.js, Axios |
| Backend | Django 5.2, Django REST Framework, SimpleJWT |
| Base de datos | SQLite |
| Servidor | Gunicorn + WhiteNoise |
| Tests | Jest + React Testing Library / Django Test Framework |

## Arquitectura

```
Kiosco/
├── backend/
│   ├── core/                 # Configuración Django
│   ├── api/                  # Modelos, serializers, views y migraciones
│   │   └── management/commands/seed_demo.py
│   ├── build.sh              # Build para Render
│   ├── start.sh              # Migrate + seed + Gunicorn para Render
│   ├── .env.example          # Plantilla de variables de entorno
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── api/client.js
│   └── package.json
├── render.yaml
└── docker-compose.yml
```

## Instalación local

### Backend

```bash
cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env   # completar SECRET_KEY y credenciales
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

El backend queda en `http://localhost:8000`.

### Frontend

```bash
cd frontend
npm install
npm start
```

El frontend queda en `http://localhost:3000`. Por defecto consume `http://localhost:8000/api/`; se puede cambiar con `REACT_APP_API_URL`.

## Variables de entorno

Todas se definen en `backend/.env` (local) o en el dashboard de Render (producción).

| Variable | Descripción |
|----------|-------------|
| `DEBUG` | `True` en local, `False` en producción |
| `SECRET_KEY` | Clave secreta de Django (obligatoria con `DEBUG=False`) |
| `ALLOWED_HOSTS` | Hosts permitidos, separados por coma |
| `CORS_ALLOWED_ORIGINS` | Orígenes permitidos del frontend |
| `CSRF_TRUSTED_ORIGINS` | Orígenes confiables para CSRF |
| `DEMO_USERNAME` / `DEMO_PASSWORD` | Credenciales del usuario demo (públicas) |
| `DJANGO_SUPERUSER_USERNAME` / `DJANGO_SUPERUSER_PASSWORD` / `DJANGO_SUPERUSER_EMAIL` | Superusuario administrador, creado por `seed_demo` |
| `TIME_ZONE` | Zona horaria (por defecto `UTC`) |
| `LOG_LEVEL` | Nivel de logging (por defecto `INFO`) |

> `.env` está en `.gitignore`. Nunca subas credenciales reales al repositorio.

## Seed de datos demo

El comando `seed_demo` es idempotente y crea:

- Usuario `demo` (sin permisos de superusuario)
- Superusuario administrador desde variables de entorno
- 29 productos, 10 clientes, 5 proveedores, 12 egresos y 24 ventas distribuidas en los últimos 30 días

```bash
python manage.py seed_demo          # crea solo si no existe
python manage.py seed_demo --reset  # borra los datos demo y vuelve a sembrar
```

Las contraseñas se almacenan hasheadas con PBKDF2 (Django). No se guardan en texto plano en la base de datos.

## Tests

```bash
# Frontend
cd frontend
npm test -- --watchAll=false

# Backend
cd backend
python manage.py test api
```

## Despliegue en Render

El archivo `render.yaml` define dos servicios:

1. **kiosco-backend** (Python): ejecuta `backend/build.sh` y `backend/start.sh`.
2. **kiosco-frontend** (Static Site): compila React y publica `frontend/build`.

Notas del despliegue:

- En el plan free el disco es **efímero**. `start.sh` ejecuta `migrate` y `seed_demo` en cada arranque para reconstruir la base.
- `SECRET_KEY` se genera automáticamente en Render (`generateValue`).
- El superusuario se configura con variables `DJANGO_SUPERUSER_*` en el dashboard (nunca en el repo).
- CORS y CSRF se restringen al dominio del frontend.

## Seguridad

- Sin credenciales reales en el código ni en las migraciones.
- `DEBUG=False`, HTTPS obligatorio, cookies seguras y HSTS en producción.
- Contraseñas hasheadas con PBKDF2.
- Aislamiento de datos por usuario en todos los endpoints.

> La contraseña del superusuario legado fue eliminada del código y de las migraciones. Si el repositorio ya estuvo publicado, no reutilices credenciales antiguas en ningún entorno.

## Roadmap

1. Migración del frontend de Create React App a **Vite** en un repositorio aparte.
2. Empaquetado como aplicación de escritorio (Electron o Tauri + Django/SQLite embebido).
3. CI/CD con GitHub Actions.
4. Documentación OpenAPI con drf-spectacular.
