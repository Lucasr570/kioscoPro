# AGENTS.md - KioscoPro

> **Guía de contexto para agentes de IA y desarrolladores**
> Este archivo contiene la información esencial para entender, mantener y mejorar el proyecto KioscoPro.

---

## 1. Visión General del Proyecto

**KioscoPro** es un sistema integral de gestión de ventas e inventario (POS - Point of Sale) diseñado para pequeños y medianos comercios. Implementa una arquitectura moderna de separación frontend/backend con API RESTful.

**Objetivo:** Sistema de grado profesional para comercialización en producción.

---

## 2. Stack Tecnológico

| Capa | Tecnología | Versión |
|------|-----------|---------|
| **Frontend** | React.js | 18.x |
| **Estilos** | Tailwind CSS | 3.4.x |
| **Iconografía** | Lucide React | 0.544.x |
| **Gráficos** | Recharts | 3.8.x |
| **Fechas** | Dayjs | 1.11.x |
| **HTTP Client** | Axios | 1.15.x |
| **Backend** | Django | 5.2.x |
| **API Framework** | Django REST Framework | - |
| **Autenticación** | SimpleJWT | - |
| **Base de Datos** | SQLite | - |
| **Servidor WSGI** | Gunicorn | - |
| **Tests Frontend** | Jest + React Testing Library | - |
| **Tests Backend** | Django Test Framework | - |

---

## 3. Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                        FRONTEND (React)                      │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │  Components │  │  Services   │  │  API Client (Axios) │  │
│  │  (UI Layer) │  │  (Logic)    │  │  (HTTP Layer)       │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼ HTTP/JSON (JWT)
┌─────────────────────────────────────────────────────────────┐
│                       BACKEND (Django)                       │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │    Views    │  │ Serializers │  │      Models         │  │
│  │  (API Layer)│  │ (Validation)│  │   (Data Layer)      │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
│                                                              │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │              Django REST Framework + SimpleJWT          │ │
│  └─────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      BASE DE DATOS                           │
│                        SQLite                                │
└─────────────────────────────────────────────────────────────┘
```

---

## 4. Estructura de Directorios

```
Kiosco/
├── backend/                    # API Django
│   ├── core/                   # Configuración principal
│   │   ├── settings.py         # Ajustes Django
│   │   ├── urls.py             # Enrutamiento raíz
│   │   ├── wsgi.py             # Punto de entrada WSGI
│   │   └── asgi.py             # Punto de entrada ASGI
│   ├── api/                    # Aplicación principal
│   │   ├── models.py           # Modelos de datos
│   │   ├── views.py            # ViewSets (lógica API)
│   │   ├── serializers.py      # Serializadores DRF
│   │   ├── urls.py             # Rutas API
│   │   ├── admin.py            # Admin Django
│   │   ├── apps.py             # Configuración app
│   │   ├── migrations/         # Migraciones DB
│   │   └── tests/              # Tests del backend
│   │       ├── test_views.py
│   │       ├── test_models.py
│   │       ├── test_serializers.py
│   │       └── test_subscriptions.py
│   ├── venv/                   # Entorno virtual Python
│   ├── db.sqlite3              # Base de datos SQLite
│   ├── Dockerfile              # Imagen Docker backend
│   ├── build.sh                # Script build Render
│   └── requirements.txt        # Dependencias Python
│
├── frontend/                   # Aplicación React
│   ├── src/
│   │   ├── components/         # Componentes UI
│   │   │   ├── SaleScreen.jsx      # Pantalla POS principal
│   │   │   ├── ProductList.jsx     # Gestión inventario
│   │   │   ├── ClientList.jsx      # Gestión clientes
│   │   │   ├── SupplierList.jsx    # Gestión proveedores
│   │   │   ├── ExpenseList.jsx     # Gestión egresos
│   │   │   ├── SalesHistory.jsx    # Historial ventas
│   │   │   ├── Reports.jsx         # Dashboard analítico
│   │   │   ├── LoginScreen.jsx     # Autenticación
│   │   │   ├── Navigation.jsx      # Navegación principal
│   │   │   ├── SaleTicketModal.jsx # Ticket de venta
│   │   │   ├── CustomSelect.jsx    # Componente select
│   │   │   └── ...                 # Más componentes
│   │   ├── services/           # Capa de servicios API
│   │   │   ├── productService.js
│   │   │   ├── saleService.js
│   │   │   ├── clientService.js
│   │   │   ├── expenseService.js
│   │   │   └── supplierService.js
│   │   ├── api/
│   │   │   └── client.js         # Configuración Axios + interceptores
│   │   ├── utils/
│   │   │   ├── jwt.js          # Parser JWT
│   │   │   └── storage.js      # Almacenamiento local
│   │   ├── mock/               # Datos mock para desarrollo
│   │   ├── __tests__/          # Tests de componentes
│   │   ├── styles.css          # Estilos globales
│   │   ├── App.jsx             # Componente raíz
│   │   └── index.js            # Punto de entrada
│   ├── public/                 # Archivos estáticos
│   ├── package.json            # Dependencias npm
│   ├── tailwind.config.js      # Configuración Tailwind
│   └── postcss.config.js       # Configuración PostCSS
│
├── docker-compose.yml          # Orquestación contenedores
├── render.yaml                 # Configuración despliegue Render
├── README.md                   # Documentación
└── .gitignore                  # Archivos ignorados Git
```

---

## 5. Modelos de Datos (Backend)

| Modelo | Descripción | Relaciones |
|--------|-------------|------------|
| **Supplier** | Proveedores de productos | ForeignKey → User |
| **Client** | Clientes con cuenta corriente | ForeignKey → User |
| **Product** | Productos del inventario | ForeignKey → User, Supplier |
| **Sale** | Registro de ventas | ForeignKey → User, Client |
| **SaleItem** | Items individuales de venta | ForeignKey → Sale, Product |
| **Expense** | Egresos/gastos operativos | ForeignKey → User |

---

## 6. Endpoints API

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/register/` | Registro de usuario |
| POST | `/api/token/` | Obtener JWT (login) |
| POST | `/api/token/refresh/` | Refrescar token |
| GET/POST | `/api/products/` | Listar/Crear productos |
| GET/PUT/DELETE | `/api/products/{id}/` | Detalle/Actualizar/Eliminar |
| GET/POST | `/api/clients/` | Listar/Crear clientes |
| GET/POST | `/api/suppliers/` | Listar/Crear proveedores |
| GET/POST | `/api/sales/` | Listar/Crear ventas |
| GET/POST | `/api/expenses/` | Listar/Crear egresos |

---

## 7. Funcionalidades Implementadas

**Frontend:**
- ✅ Punto de Venta (POS) con escaneo de códigos de barras
- ✅ Gestión de inventario con control de stock
- ✅ Gestión de clientes con cuentas corrientes
- ✅ Gestión de proveedores
- ✅ Registro de egresos/gastos
- ✅ Historial de ventas con filtros por fecha
- ✅ Dashboard analítico con gráficos (Recharts)
- ✅ Sistema de reportes con exportación CSV
- ✅ Generación de tickets de venta
- ✅ Diseño responsivo (mobile-first)
- ✅ Autenticación JWT con refresh tokens

**Backend:**
- ✅ API RESTful completa
- ✅ Autenticación JWT (SimpleJWT)
- ✅ Validación de reglas de negocio (abonos, cuentas)
- ✅ Aislamiento de datos por usuario (multi-tenancy básico)
- ✅ Migraciones de base de datos
- ✅ Tests automatizados

---

## 8. Tests

**Frontend (Jest + React Testing Library):**
- Tests de componentes: `SaleScreen`, `LoginScreen`, `Reports`, `SalesHistory`, `ClientList`, `ExpenseList`, `SaleItem`
- Tests de servicios: `productService`
- Carga de datos, interacciones de usuario, validaciones

**Nota:** El sistema de suscripciones y panel de administración fue eliminado en la v1.1.0 para simplificar la versión web de portfolio.

**Backend (Django Test Framework):**
- Tests de modelos: `ModelTests`
- Tests de vistas: `ViewTests` (flujo de venta completo)
- Tests de serializers: `SerializerTests` (validaciones de abono/cuenta)

---

## 9. Despliegue

**Desarrollo:**
- `docker-compose.yml` para levantar backend + frontend
- Backend: `python manage.py runserver`
- Frontend: `npm start`

**Producción (Render):**
- Backend: Web Service Python con Gunicorn
- Frontend: Static Site con build de React
- Configuración en `render.yaml`

---

## 10. Reglas de Desarrollo

### 10.1 Convenciones de Código

**Frontend (React/JavaScript):**
- Usar componentes funcionales con hooks
- Nombres de componentes en PascalCase
- Nombres de funciones y variables en camelCase
- Usar `const` por defecto, `let` solo cuando sea necesario
- Evitar `var`
- Usar arrow functions
- Importaciones ordenadas: React → Librerías → Componentes → Servicios → Utils
- Tests junto a los componentes en `__tests__/`

**Backend (Python/Django):**
- Seguir PEP 8
- Nombres de clases en PascalCase
- Nombres de funciones y variables en snake_case
- Usar type hints cuando sea posible
- Docstrings para funciones y clases
- Tests en directorio `tests/`

### 10.2 Diseño Responsivo

**Principios:**
- **Mobile-First**: Diseñar primero para móvil, luego escalar a tablet y desktop
- **Breakpoints de Tailwind**: Usar `sm:`, `md:`, `lg:`, `xl:` apropiadamente
- **Contenedores flexibles**: Usar `max-w-*` y `mx-auto` para centrar contenido
- **Grid responsivo**: Usar `grid-cols-1 md:grid-cols-2 lg:grid-cols-3` según corresponda
- **Tipografía escalable**: Usar clases de Tailwind para tamaños de texto responsivos
- **Imágenes y iconos**: Asegurar que se vean bien en todos los tamaños de pantalla
- **Touch-friendly**: Botones y elementos interactivos con tamaño mínimo de 44px en móvil

**Verificación:**
- Probar en múltiples tamaños de pantalla (320px, 768px, 1024px, 1440px)
- Verificar que el contenido sea legible sin zoom en móvil
- Asegurar que los modales y overlays funcionen correctamente en móvil

### 10.3 Comentarios en Código

**Reglas:**
- **Idioma**: Todos los comentarios deben estar en español
- **Necesidad**: Comentar solo cuando la lógica no sea evidente por sí misma
- **No comentar en exceso**: Evitar comentarios obvios o redundantes
- **Código autodocumentado**: Preferir nombres descriptivos sobre comentarios

**Ejemplos de cuándo comentar:**
```javascript
// ✅ Correcto: Explicar lógica de negocio compleja
// Calcula el total con impuestos incluidos según la categoría del producto
const totalConImpuestos = calcularTotal(producto, cantidad);

// ✅ Correcto: Explicar decisiones técnicas no obvias
// Usamos Promise.all para cargar productos y clientes en paralelo
// y reducir el tiempo de carga inicial
const [productos, clientes] = await Promise.all([...]);

// ❌ Incorrecto: Comentar lo obvio
// Suma 1 a la cantidad
setCantidad(cantidad + 1);
```

```python
# ✅ Correcto: Explicar regla de negocio
# Los abonos no pueden superar la deuda actual del cliente
if abono > cliente.debt:
    raise ValidationError("El abono excede la deuda")

# ❌ Incorrecto: Comentar lo obvio
# Guardar el cliente en la base de datos
cliente.save()
```

### 10.4 Flujo de Trabajo

1. Crear rama desde `main` para cada feature
2. Seguir Conventional Commits: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`
3. Ejecutar tests antes de hacer commit
4. Crear Pull Request con descripción detallada
5. Code Review antes de mergear

### 10.5 Manejo de Errores

**Frontend:**
- Usar try/catch en llamadas API
- Mostrar mensajes de error amigables al usuario
- Loggear errores en consola para debugging

**Backend:**
- Usar respuestas de error consistentes: `{"error": "mensaje"}`
- Códigos HTTP apropiados (400, 401, 403, 404, 500)
- Validaciones en serializers

### 10.6 Seguridad

- Nunca hardcodear credenciales o secretos
- Usar variables de entorno para configuraciones sensibles
- Validar y sanitizar todas las entradas del usuario
- Mantener dependencias actualizadas
- Revisar vulnerabilidades con `npm audit` y `pip audit`

---

## 11. Áreas de Mejora Prioritarias

### 🔴 Críticas (Producción)

| # | Mejora | Descripción | Impacto |
|---|--------|-------------|---------|
| 1 | **Variables de Entorno** | Mover SECRET_KEY, DEBUG, credenciales DB a variables de entorno con `python-decouple` o `django-environ` | Seguridad crítica |
| 2 | **CORS Restrictivo** | Configurar `CORS_ALLOWED_ORIGINS` con dominios específicos en lugar de `CORS_ALLOW_ALL_ORIGINS = True` | Seguridad |
| 3 | **DEBUG = False** | Asegurar que DEBUG esté desactivado en producción | Seguridad |
| 4 | **HTTPS Obligatorio** | Forzar SSL/TLS en producción | Seguridad |

### 🟠 Alta Prioridad

| # | Mejora | Descripción | Impacto |
|---|--------|-------------|---------|
| 6 | **Documentación API (Swagger)** | Implementar `drf-spectacular` para documentación automática OpenAPI/Swagger | Mantenibilidad |
| 7 | **CI/CD Pipeline** | Configurar GitHub Actions para tests automáticos y despliegue | Calidad, velocidad |
| 8 | **Rate Limiting** | Agregar `django-ratelimit` o `DRF throttling` para prevenir abuso | Seguridad, estabilidad |
| 9 | **Logging Estructurado** | Configurar logging con formato JSON y niveles apropiados | Debugging, monitoreo |
| 10 | **Manejo de Errores Global** | Implementar middleware de manejo de errores consistente | UX, debugging |

### 🟡 Media Prioridad

| # | Mejora | Descripción | Impacto |
|---|--------|-------------|---------|
| 11 | **Dockerfile Frontend** | Crear Dockerfile para build de producción del frontend | Despliegue |
| 12 | **Optimización de Queries** | Usar `select_related` y `prefetch_related` para reducir consultas N+1 | Rendimiento |
| 13 | **Caché** | Implementar caché con Redis para datos frecuentes | Rendimiento |
| 14 | **Tests de Integración** | Agregar tests E2E con Cypress o Playwright | Cobertura |
| 15 | **Monitoreo** | Implementar Sentry o similar para tracking de errores | Confiabilidad |

### 🟢 Mejoras Futuras

| # | Mejura | Descripción | Impacto |
|---|--------|-------------|---------|
| 15 | **Notificaciones** | Sistema de alertas para stock bajo, suscripciones por vencer | UX |
| 16 | **Exportación PDF** | Generación de reportes en PDF además de CSV | Funcionalidad |
| 17 | **Multi-idioma** | Implementar i18n con `react-i18next` y Django i18n | Internacionalización |
| 18 | **App Móvil** | Considerar React Native para versión móvil | Alcance |
| 19 | **Integración Pagos** | Integrar MercadoPago o Stripe para pagos online | Monetización |
| 20 | **App Escritorio** | Empaquetar con Electron o PyInstaller para instalable ejecutable | Distribución |

---

## 12. Comandos Útiles

### Frontend
```bash
# Instalar dependencias
npm install

# Desarrollo
npm start

# Tests
npm test -- --watchAll=false

# Build producción
npm run build

# Auditoría de seguridad
npm audit
```

### Backend
```bash
# Activar entorno virtual
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Instalar dependencias
pip install -r requirements.txt

# Migraciones
python manage.py makemigrations
python manage.py migrate

# Tests
python manage.py test api

# Servidor desarrollo
python manage.py runserver

# Shell Django
python manage.py shell
```

### Docker
```bash
# Levantar servicios
docker-compose up -d

# Ver logs
docker-compose logs -f

# Detener servicios
docker-compose down
```

---

## 13. Hoja de Ruta del Proyecto

### Fase 1: Web Portfolio (Actual)
- ✅ Sistema web completo con React + Django
- ✅ SQLite como base de datos embebida
- ✅ Despliegue en Render para demostración
- ✅ Enfoque en presentación profesional para portfolio

### Fase 2: App Escritorio (Futuro)
- Empaquetar como aplicación de escritorio con instalable ejecutable
- Opciones: Electron (web) o PyInstaller (Python)
- Base de datos SQLite local embebida
- Instalador para Windows (.exe) y macOS (.dmg)
- Sin necesidad de servidor externo

---

## 14. Contacto y Referencias

- **Repositorio:** [URL del repositorio]
- **Documentación Django:** https://docs.djangoproject.com/en/5.2/
- **Documentación DRF:** https://www.django-rest-framework.org/
- **Documentación React:** https://react.dev/
- **Documentación Tailwind:** https://tailwindcss.com/docs
- **Documentación Electron:** https://www.electronjs.org/docs
- **Documentación PyInstaller:** https://pyinstaller.org/

---

*Última actualización: 2026-10-03*
*Versión del documento: 1.2.0*
*Cambio: Eliminado sistema de suscripciones y panel de administración*
