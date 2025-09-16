# Expenses Tracker Backend

API REST para aplicación de seguimiento de gastos con predicciones usando machine learning.

## Tecnologías utilizadas

- **Python 3.9+**
- **Django 4.2**
- **Django REST Framework**
- **PostgreSQL**
- **Poetry** (gestión de dependencias)
- **scikit-learn** (predicciones)
- **pandas & numpy** (análisis de datos)

## Configuración inicial

### 1. Clonar y configurar el proyecto

```bash
# Clonar el repositorio
git clone <tu-repo>
cd expenses-tracker-backend

# Instalar dependencias con Poetry
poetry install

# Activar el entorno virtual
poetry shell
```

### 2. Variables de entorno

```bash
# Copiar el archivo de ejemplo
cp .env.example .env

# Editar las variables según tu configuración
nano .env
```

### 3. Base de datos

```bash
# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Crear superusuario (opcional)
python manage.py createsuperuser
```

### 4. Ejecutar el servidor de desarrollo

```bash
python manage.py runserver
```

## Estructura del proyecto

```
src/
├── src/          # Configuración principal
│   ├── settings/             # Settings separados por entorno
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   ├── urls.py
│   └── wsgi.py
├── users/                    # App de usuarios
├── transactions/             # App de transacciones
├── predictions/              # App de predicciones ML
├── manage.py
└── pyproject.toml
```

## APIs principales

### Autenticación

- `POST /api/auth/login/` - Iniciar sesión
- `POST /api/auth/register/` - Registrar usuario
- `POST /api/auth/refresh/` - Renovar token

### Transacciones

- `GET /api/transactions/` - Listar transacciones
- `POST /api/transactions/` - Crear transacción
- `GET /api/transactions/summary/` - Resumen financiero
- `GET /api/transactions/prediction/` - Predicciones

## Comandos útiles

```bash
# Ejecutar tests
poetry run pytest

# Formatear código
poetry run black .

# Linter
poetry run flake8

# Instalar nueva dependencia
poetry add nombre-paquete

# Instalar dependencia de desarrollo
poetry add --group dev nombre-paquete
```

## Deployment

### Variables de entorno para producción

```bash
DEBUG=False
DJANGO_SETTINGS_MODULE=src.settings.production
SECRET_KEY=tu-secret-key-segura
DB_NAME=tu-db-produccion
DB_USER=tu-usuario
DB_PASSWORD=tu-password
DB_HOST=tu-host
ALLOWED_HOST=tu-dominio.com
```

### Railway/Render

1. Conectar repositorio
2. Configurar variables de entorno
3. El archivo `railway.toml` o configuración automática se encargará del resto

## Contribuir

1. Fork el proyecto
2. Crear una rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit los cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear un Pull Request
