# Sky Data Bogota - Backend API

API REST para el sistema de monitoreo ambiental de Bogotá. Desarrollada con FastAPI y optimizada para despliegue en AWS Lambda usando SAM (Serverless Application Model).

**Cumplimiento de Normas ISO:**
- ✅ ISO/IEC 12207:2017 - Procesos del ciclo de vida del software
- ✅ ISO/IEC/IEEE 24748:2018 - Gestión del ciclo de vida
- ✅ ISO/IEC/IEEE 29119:2013 - Pruebas de software

## 📋 Tabla de Contenidos

- [Características](#características)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Desarrollo Local](#desarrollo-local)
- [Testing](#testing)
- [Despliegue](#despliegue)
- [Documentación ISO](#documentación-iso)
- [Comandos Útiles](#comandos-útiles)

## ✨ Características

### Tecnología
- **FastAPI**: Framework moderno y de alto rendimiento
- **AWS Lambda**: Despliegue serverless escalable
- **PostgreSQL + PostGIS**: Base de datos con soporte geoespacial
- **AWS Secrets Manager**: Gestión segura de credenciales
- **GeoJSON**: Endpoints optimizados para aplicaciones de mapas
- **SAM**: Infraestructura como código
- **Poetry**: Gestión moderna de dependencias

### Cumplimiento de Estándares
- **ISO 12207**: Gestión de configuración completa
- **ISO 24748**: Trazabilidad de requisitos implementada
- **ISO 29119**: Framework de testing estructurado por niveles

## 📁 Estructura del Proyecto

```
backend/
├── app/                                    # Código de la aplicación
│   ├── api/v1/endpoints/                  # Endpoints REST
│   │   ├── health.py                      # Health check
│   │   └── stations.py                    # Estaciones IoT
│   ├── core/                              # Configuración
│   │   ├── config.py                      # Settings con Pydantic
│   │   └── secrets.py                     # AWS Secrets Manager
│   ├── db/                                # Base de datos
│   │   └── session.py                     # SQLAlchemy session
│   ├── models/                            # Modelos de datos
│   │   └── iot_station.py                # Modelo IoTStation
│   ├── schemas/                           # Schemas Pydantic
│   │   ├── geojson.py                    # GeoJSON schemas
│   │   └── health.py                     # Health schema
│   ├── services/                          # Lógica de negocio
│   │   └── geojson_service.py            # Servicio GeoJSON
│   └── main.py                            # App FastAPI + Mangum
│
├── tests/                                  # Tests (ISO 29119)
│   ├── unit/                              # Component Testing
│   ├── integration/                       # Integration Testing
│   ├── system/                            # System Testing
│   └── acceptance/                        # Acceptance Testing
│
├── docs/                                   # Documentación ISO
│   ├── requirements/                      # ISO 24748
│   │   └── REQUIREMENTS_TRACEABILITY_MATRIX.md
│   ├── testing/                           # ISO 29119
│   │   ├── TEST_PLAN.md
│   │   └── TEST_CASES.md
│   ├── configuration-management/          # ISO 12207
│   │   └── CONFIGURATION_MANAGEMENT_PLAN.md
│   └── ISO_COMPLIANCE.md                  # Cumplimiento general
│
├── pyproject.toml                         # Configuración Poetry
├── template.yaml                          # SAM template (IaC)
├── samconfig.toml                         # Configuración SAM
├── CHANGELOG.md                           # Control de versiones
├── Makefile                               # Comandos útiles
└── .pre-commit-config.yaml               # Hooks de calidad
```

## 🔧 Requisitos Previos

### Herramientas Necesarias

#### 1. Python 3.11+
```bash
python --version  # Debe ser >= 3.11
```

#### 2. Poetry (Gestor de Dependencias)
```bash
# Instalación
curl -sSL https://install.python-poetry.org | python3 -

# Verificar
poetry --version
```

#### 3. AWS SAM CLI (para despliegue)
```bash
# macOS
brew install aws-sam-cli

# Verificar
sam --version
```

#### 4. AWS CLI (configurado)
```bash
# macOS
brew install awscli

# Configurar credenciales
aws configure
```

#### 5. Docker (para testing local con SAM)
```bash
docker --version
```

### Base de Datos

PostgreSQL 13+ con extensión PostGIS:

```sql
CREATE DATABASE sky_data_bogota;
\c sky_data_bogota
CREATE EXTENSION postgis;
```

## 🚀 Instalación

### 1. Clonar Repositorio
```bash
git clone <repository-url>
cd sky_data_bogota/backend
```

### 2. Instalar Dependencias con Poetry

```bash
# Producción
make install

# Desarrollo (incluye herramientas de testing y calidad)
make dev
```

O manualmente:
```bash
# Producción
poetry install --no-dev

# Desarrollo
poetry install
```

### 3. Configurar Variables de Entorno

```bash
cp .env.example .env
```

Editar `.env`:
```env
ENVIRONMENT=development
AWS_REGION=us-east-1
DB_SECRET_NAME=sky-data-db-credentials
```

### 4. Configurar AWS Secrets Manager

Crear secreto con credenciales de BD:

```bash
aws secretsmanager create-secret \
    --name sky-data-db-credentials \
    --description "Database credentials for Sky Data Bogota" \
    --secret-string '{
        "host": "your-db-host.rds.amazonaws.com",
        "port": "5432",
        "username": "postgres",
        "password": "your-secure-password",
        "dbname": "sky_data_bogota"
    }'
```

### 5. Instalar Pre-commit Hooks (Opcional)

```bash
make pre-commit-install
```

## 💻 Desarrollo Local

### Ejecutar API Localmente

#### Opción 1: Con Uvicorn (Recomendado para desarrollo)
```bash
make local-uvicorn

# La API estará disponible en:
# - App: http://localhost:8000
# - Docs: http://localhost:8000/docs
# - ReDoc: http://localhost:8000/redoc
```

#### Opción 2: Con SAM Local (Simula Lambda)
```bash
make local

# API en http://localhost:3000
```

### Verificar Funcionamiento

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Documentación interactiva
open http://localhost:8000/docs
```

## 🧪 Testing (ISO 29119)

El proyecto implementa testing estructurado según **ISO/IEC/IEEE 29119**.

### Ejecutar Todos los Tests

```bash
make test
```

### Tests por Nivel (ISO 29119-3)

```bash
# Component Testing (Unit Tests)
make test-unit

# Integration Testing
make test-integration

# System Testing
make test-system

# Acceptance Testing
make test-acceptance
```

### Tests con Cobertura

```bash
# Generar reporte de cobertura
make test-cov

# Ver reporte HTML
open docs/testing/reports/coverage/index.html
```

### Tests en Paralelo

```bash
make test-parallel
```

### Documentación de Testing

- **Plan de Pruebas**: [docs/testing/TEST_PLAN.md](docs/testing/TEST_PLAN.md)
- **Casos de Prueba**: [docs/testing/TEST_CASES.md](docs/testing/TEST_CASES.md)

## 🏗️ Calidad de Código

### Formateo

```bash
# Formatear código con Black e isort
make format

# Solo verificar sin modificar
make format-check
```

### Linting

```bash
# Ejecutar todos los linters (flake8, mypy, pylint)
make lint
```

### Security Check

```bash
# Escaneo de seguridad con Bandit
make security-check
```

### Pre-commit (Automático)

```bash
# Ejecutar todos los checks
make pre-commit-run
```

## 🚢 Despliegue en AWS Lambda

### 1. Validar Template SAM

```bash
make validate
```

### 2. Build

```bash
make build
```

### 3. Desplegar

#### Primera vez (Modo guiado)
```bash
sam deploy --guided
```

Configuración:
- Stack Name: `sky-data-api`
- AWS Region: `us-east-1`
- Parameter Environment: `development`
- Parameter DBSecretName: `sky-data-db-credentials`
- Confirmar cambios: Y
- Permitir creación de roles IAM: Y

#### Despliegues Posteriores

```bash
# Development
make deploy

# Staging
make deploy-staging

# Production
make deploy-prod
```

### 4. Ver Logs

```bash
make logs
```

### 5. Limpiar Stack

```bash
make delete
```

## 📊 Endpoints Disponibles

### Health Check
```http
GET /api/v1/health
```

**Respuesta:**
```json
{
  "status": "healthy",
  "timestamp": "2024-10-17T15:30:00",
  "version": "1.0.0",
  "environment": "development",
  "database": "connected"
}
```

### Obtener Estaciones (GeoJSON)
```http
GET /api/v1/stations/geojson?active_only=true&station_type=air_quality
```

**Parámetros:**
- `active_only` (bool): Solo estaciones activas (default: true)
- `station_type` (string): Filtrar por tipo (opcional)

### Obtener Estación Individual
```http
GET /api/v1/stations/{station_id}/geojson
```

## 📚 Documentación ISO

El proyecto cumple con las siguientes normas ISO:

### ISO/IEC 12207:2017 - Ciclo de Vida del Software

**Documento:** [docs/configuration-management/CONFIGURATION_MANAGEMENT_PLAN.md](docs/configuration-management/CONFIGURATION_MANAGEMENT_PLAN.md)

- ✅ Gestión de configuración
- ✅ Control de versiones (Git + SemVer)
- ✅ Gestión de cambios
- ✅ Baselines identificadas
- ✅ Auditorías planificadas

### ISO/IEC/IEEE 24748:2018 - Gestión del Ciclo de Vida

**Documento:** [docs/requirements/REQUIREMENTS_TRACEABILITY_MATRIX.md](docs/requirements/REQUIREMENTS_TRACEABILITY_MATRIX.md)

- ✅ Trazabilidad de requisitos
- ✅ Requisitos → Diseño → Código → Tests
- ✅ Análisis de impacto de cambios
- ✅ Gestión de requisitos

### ISO/IEC/IEEE 29119:2013 - Testing de Software

**Documentos:**
- [docs/testing/TEST_PLAN.md](docs/testing/TEST_PLAN.md)
- [docs/testing/TEST_CASES.md](docs/testing/TEST_CASES.md)

- ✅ Plan de pruebas completo
- ✅ Casos de prueba documentados
- ✅ 4 niveles de testing (unit, integration, system, acceptance)
- ✅ Estrategia de testing definida
- ✅ Métricas de calidad

### Resumen de Cumplimiento

**Documento:** [docs/ISO_COMPLIANCE.md](docs/ISO_COMPLIANCE.md)

**Nivel de Cumplimiento: 85%**

## ⚙️ Comandos Útiles

Todos los comandos disponibles en el [Makefile](Makefile):

```bash
# Ver todos los comandos
make help

# Instalación y Setup
make install              # Instalar dependencias
make dev                  # Instalar con herramientas de desarrollo

# Desarrollo Local
make local-uvicorn        # Ejecutar con uvicorn
make local                # Ejecutar con SAM local

# Testing (ISO 29119)
make test                 # Todos los tests
make test-unit            # Solo tests unitarios
make test-integration     # Tests de integración
make test-system          # Tests de sistema
make test-acceptance      # Tests de aceptación
make test-cov             # Tests con cobertura
make test-parallel        # Tests en paralelo

# Calidad de Código
make format               # Formatear código
make format-check         # Verificar formato
make lint                 # Ejecutar linters
make security-check       # Escaneo de seguridad

# Pre-commit
make pre-commit-install   # Instalar hooks
make pre-commit-run       # Ejecutar checks

# Build y Deploy
make build                # Build SAM
make validate             # Validar template
make deploy               # Deploy development
make deploy-staging       # Deploy staging
make deploy-prod          # Deploy production
make logs                 # Ver logs de Lambda

# Limpieza
make clean                # Limpiar artefactos de build
make delete               # Eliminar stack de AWS
```

## 🔐 Seguridad

- Credenciales en AWS Secrets Manager
- Sin secretos en código fuente
- Conexiones encriptadas a BD
- Políticas IAM mínimas necesarias
- Escaneo de seguridad con Bandit
- CORS configurado

## 📈 Monitoreo

### CloudWatch Logs

```bash
# Logs en tiempo real
aws logs tail /aws/lambda/sky-data-api-development --follow

# Filtrar errores
aws logs filter-log-events \
  --log-group-name /aws/lambda/sky-data-api-development \
  --filter-pattern "ERROR"
```

### Métricas Clave

- Invocations
- Duration (p95 < 2s)
- Errors
- Throttles
- Concurrent Executions

## 🐛 Troubleshooting

### Error: "Secret not found"

```bash
# Verificar que el secreto existe
aws secretsmanager describe-secret --secret-id sky-data-db-credentials
```

### Error: "Database connection timeout"

- Verificar security groups de RDS
- Confirmar que Lambda está en la misma VPC que RDS
- Revisar conectividad de subnets

### Error: "Module not found"

```bash
# Reconstruir con contenedor
sam build --use-container
```

## 🤝 Contribuir

1. Crear feature branch: `git checkout -b feature/nueva-funcionalidad`
2. Hacer cambios y commit: `git commit -m "feat: descripción"`
3. Ejecutar tests: `make test`
4. Ejecutar linters: `make lint`
5. Push: `git push origin feature/nueva-funcionalidad`
6. Crear Pull Request

### Convención de Commits

Seguimos [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

[optional body]

[optional footer]
```

**Tipos:**
- `feat`: Nueva funcionalidad
- `fix`: Corrección de bug
- `docs`: Documentación
- `test`: Tests
- `refactor`: Refactorización
- `chore`: Mantenimiento

## 📄 Licencia

MIT License

## 👥 Equipo

Sky Data Team

## 📞 Soporte

Para reportar issues o solicitar features, usar el sistema de issues del repositorio.

## 🔗 Enlaces Útiles

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [AWS SAM Documentation](https://docs.aws.amazon.com/serverless-application-model/)
- [Poetry Documentation](https://python-poetry.org/docs/)
- [ISO 12207 Overview](https://www.iso.org/standard/63712.html)
- [ISO 29119 Overview](https://www.iso.org/standard/45142.html)

---

**Version:** 1.0.0
**Last Updated:** 2024-10-17
**ISO Compliant:** ✅
