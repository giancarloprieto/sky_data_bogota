# Plan de Gestión de Configuración
## ISO/IEC 12207:2017 - Configuration Management Process

**Proyecto:** Sky Data Bogota API
**Versión:** 1.0.0
**Fecha:** 2024-10-17
**Estado:** Aprobado

---

## 1. Introducción

### 1.1 Propósito
Este documento establece el plan de gestión de configuración para el proyecto Sky Data Bogota, siguiendo los lineamientos de ISO/IEC 12207:2017, sección 6.3.5 (Configuration Management Process) e ISO/IEC/IEEE 24748.

### 1.2 Alcance
El plan cubre:
- Identificación de elementos de configuración
- Control de cambios
- Gestión de versiones
- Auditorías de configuración
- Gestión de releases

### 1.3 Referencias
- ISO/IEC 12207:2017 - Procesos del ciclo de vida del software
- ISO/IEC/IEEE 24748:2018 - Gestión del ciclo de vida del sistema
- Semantic Versioning 2.0.0
- Git Flow Workflow

---

## 2. Organización y Responsabilidades

### 2.1 Roles y Responsabilidades

| Rol | Responsabilidad | Persona |
|-----|----------------|---------|
| Configuration Manager | Gestión general de configuración | TBD |
| Tech Lead | Aprobación de cambios arquitectónicos | TBD |
| Desarrolladores | Seguir procesos de CM, crear cambios | Team |
| QA Lead | Validación de configuraciones | TBD |
| DevOps Engineer | Gestión de ambientes y despliegues | TBD |

### 2.2 Comité de Control de Cambios (CCB)

**Miembros:**
- Tech Lead (Presidente)
- Product Owner
- QA Lead
- DevOps Engineer
- Configuration Manager

**Responsabilidades:**
- Revisar y aprobar cambios mayores
- Evaluar impacto de cambios
- Priorizar backlog de cambios

---

## 3. Elementos de Configuración (CIs)

### 3.1 Identificación de CIs

**Categorías de Configuration Items:**

#### 3.1.1 Código Fuente
```
CI-CODE-001: Aplicación FastAPI
├── app/
│   ├── api/          # CI-CODE-001-A
│   ├── core/         # CI-CODE-001-B
│   ├── db/           # CI-CODE-001-C
│   ├── models/       # CI-CODE-001-D
│   ├── schemas/      # CI-CODE-001-E
│   └── services/     # CI-CODE-001-F
```

#### 3.1.2 Configuración
```
CI-CONFIG-001: Configuración de aplicación
├── pyproject.toml            # CI-CONFIG-001-A
├── template.yaml             # CI-CONFIG-001-B (SAM)
├── samconfig.toml            # CI-CONFIG-001-C
└── .env.example              # CI-CONFIG-001-D
```

#### 3.1.3 Infraestructura como Código
```
CI-IAC-001: Infraestructura AWS
├── template.yaml             # SAM template
└── samconfig.toml            # Configuración por ambiente
```

#### 3.1.4 Documentación
```
CI-DOC-001: Documentación técnica
├── docs/requirements/        # CI-DOC-001-A
├── docs/design/              # CI-DOC-001-B
├── docs/testing/             # CI-DOC-001-C
└── docs/deployment/          # CI-DOC-001-D
```

#### 3.1.5 Tests
```
CI-TEST-001: Casos de prueba
├── tests/unit/               # CI-TEST-001-A
├── tests/integration/        # CI-TEST-001-B
├── tests/system/             # CI-TEST-001-C
└── tests/acceptance/         # CI-TEST-001-D
```

### 3.2 Nomenclatura de Versiones

**Semantic Versioning (SemVer 2.0.0):**

```
MAJOR.MINOR.PATCH

Ejemplo: 1.2.3
- MAJOR (1): Cambios incompatibles en API
- MINOR (2): Nueva funcionalidad compatible
- PATCH (3): Bug fixes compatibles
```

**Versiones Pre-release:**
```
1.0.0-alpha.1    # Desarrollo inicial
1.0.0-beta.1     # Testing interno
1.0.0-rc.1       # Release candidate
1.0.0            # Producción
```

### 3.3 Líneas Base (Baselines)

| Baseline | Descripción | Contenido | Cuándo |
|----------|-------------|-----------|--------|
| Development Baseline | Código en desarrollo | Feature branches | Continuo |
| Integration Baseline | Código integrado | `develop` branch | Cada sprint |
| Release Baseline | Código para release | `release/*` branches | Pre-release |
| Production Baseline | Código en producción | `main` branch + tags | Cada release |

---

## 4. Control de Versiones

### 4.1 Estrategia de Branching - Git Flow

```
main (production)
├── release/v1.0.0
│   └── develop
│       ├── feature/api-geojson
│       ├── feature/health-endpoint
│       └── bugfix/fix-coordinates
└── hotfix/critical-bug
```

**Branches y sus propósitos:**

| Branch | Propósito | Naming Convention | Merge a |
|--------|-----------|-------------------|---------|
| `main` | Producción estable | `main` | - |
| `develop` | Integración de features | `develop` | `main` |
| `feature/*` | Nuevas funcionalidades | `feature/nombre-feature` | `develop` |
| `bugfix/*` | Corrección de bugs | `bugfix/descripcion-bug` | `develop` |
| `hotfix/*` | Fixes urgentes producción | `hotfix/descripcion` | `main` + `develop` |
| `release/*` | Preparación de release | `release/v1.0.0` | `main` + `develop` |

### 4.2 Proceso de Commits

**Formato de Commit Messages (Conventional Commits):**

```
<type>(<scope>): <subject>

[optional body]

[optional footer]
```

**Tipos permitidos:**
- `feat`: Nueva funcionalidad
- `fix`: Corrección de bug
- `docs`: Cambios en documentación
- `style`: Formateo, sin cambios de código
- `refactor`: Refactorización de código
- `test`: Agregar o modificar tests
- `chore`: Tareas de mantenimiento
- `perf`: Mejoras de performance
- `ci`: Cambios en CI/CD

**Ejemplos:**
```bash
feat(api): add GeoJSON endpoint for IoT stations

Implements endpoint to return all active IoT stations
in GeoJSON format for map visualization.

Closes #123

---

fix(db): correct coordinate order in PostGIS query

Changed from [lat, lon] to [lon, lat] to comply with
GeoJSON specification.

Fixes #456

---

docs(testing): add ISO 29119 test plan

Added comprehensive test plan following ISO 29119
standards for software testing.
```

### 4.3 Tags de Versión

**Creación de tags:**
```bash
# Tag para release
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0

# Tag para pre-release
git tag -a v1.0.0-beta.1 -m "Beta version 1.0.0-beta.1"
git push origin v1.0.0-beta.1
```

**Convención de tags:**
- Producción: `v1.0.0`
- Pre-release: `v1.0.0-rc.1`
- Hotfix: `v1.0.1`

---

## 5. Gestión de Cambios

### 5.1 Proceso de Control de Cambios

```mermaid
graph TD
    A[Solicitud de Cambio] --> B{Tipo de Cambio}
    B -->|Menor| C[Aprobación Tech Lead]
    B -->|Mayor| D[CCB Review]
    C --> E[Implementación]
    D --> F{Aprobado?}
    F -->|Sí| E
    F -->|No| G[Rechazado]
    E --> H[Code Review]
    H --> I[Testing]
    I --> J[Merge]
    J --> K[Deploy]
```

### 5.2 Categorías de Cambios

| Categoría | Descripción | Aprobación | Ejemplo |
|-----------|-------------|------------|---------|
| Trivial | Cambios mínimos sin impacto | Desarrollador | Typos, formato |
| Menor | Cambios pequeños de funcionalidad | Tech Lead | Bug fixes |
| Mayor | Nueva funcionalidad o cambio arquitectónico | CCB | Nuevos endpoints |
| Crítico | Cambios de seguridad o performance | CCB + Product Owner | Security patches |

### 5.3 Plantilla de Solicitud de Cambio

```markdown
## Change Request: CR-YYYY-NNN

**Fecha:** YYYY-MM-DD
**Solicitante:** Nombre
**Tipo:** [Trivial/Menor/Mayor/Crítico]

### Descripción
[Descripción detallada del cambio]

### Justificación
[Por qué es necesario este cambio]

### Impacto
- [ ] API
- [ ] Base de Datos
- [ ] Infraestructura
- [ ] Documentación

### Elementos de Configuración Afectados
- CI-CODE-001-A: API Endpoints
- CI-CONFIG-001-B: SAM Template

### Estimación de Esfuerzo
[Horas/días estimados]

### Riesgos
[Riesgos identificados]

### Plan de Rollback
[Cómo revertir si falla]

### Aprobaciones
- [ ] Tech Lead
- [ ] QA Lead
- [ ] CCB (si aplica)
```

---

## 6. Gestión de Releases

### 6.1 Proceso de Release

**Fases del Release:**

1. **Planning**
   - Definir scope del release
   - Identificar features a incluir
   - Crear release branch

2. **Development**
   - Implementación de features
   - Code reviews
   - Testing continuo

3. **Stabilization**
   - Freeze de features
   - Bug fixing
   - Testing intensivo

4. **Release**
   - Crear tag de versión
   - Generar release notes
   - Deploy a producción

5. **Post-Release**
   - Monitoreo
   - Hotfixes si necesario
   - Retrospectiva

### 6.2 Checklist de Release

```markdown
## Release Checklist v1.0.0

### Pre-Release
- [ ] Todos los tests pasan (unit, integration, system)
- [ ] Cobertura de código ≥ 80%
- [ ] Code review completado
- [ ] Documentación actualizada
- [ ] Release notes preparadas
- [ ] Changelog actualizado
- [ ] Version number actualizado en pyproject.toml
- [ ] Security scan completado (Bandit)
- [ ] Performance testing ejecutado
- [ ] Aprobación de QA
- [ ] Aprobación de Tech Lead

### Release
- [ ] Merge de release branch a main
- [ ] Crear tag vX.Y.Z
- [ ] Build de producción
- [ ] Deploy a staging para smoke tests
- [ ] Smoke tests pasan
- [ ] Deploy a producción
- [ ] Verificar health checks

### Post-Release
- [ ] Monitoreo activo por 24h
- [ ] Merge de main a develop
- [ ] Comunicar release a stakeholders
- [ ] Cerrar issues relacionadas
- [ ] Archivar documentación de release
```

### 6.3 Release Notes Template

```markdown
# Release Notes - Sky Data Bogota API v1.0.0

**Release Date:** 2024-10-17
**Release Type:** Major Release

## 🎉 Highlights

- Implementación inicial del API REST
- Endpoints GeoJSON para estaciones IoT
- Integración con AWS Lambda
- Soporte para PostgreSQL + PostGIS

## ✨ New Features

- **[API]** Health check endpoint (#001)
- **[API]** GeoJSON endpoints para estaciones (#002)
- **[DB]** Integración con AWS Secrets Manager (#003)
- **[Deploy]** SAM template para deployment (#004)

## 🐛 Bug Fixes

- N/A (primera release)

## 🔧 Improvements

- Optimización de queries de base de datos
- Caching de secretos de AWS

## 📚 Documentation

- Plan de pruebas ISO 29119
- Casos de prueba documentados
- README actualizado

## 🚨 Breaking Changes

- N/A (primera release)

## 📦 Dependencies

- FastAPI 0.115.0
- Python 3.11+
- PostgreSQL 13+ con PostGIS

## 🔗 Links

- [Changelog](CHANGELOG.md)
- [Documentation](docs/)
- [Known Issues](https://github.com/project/issues)

## 👥 Contributors

- Team Sky Data

---

**Full Changelog**: https://github.com/project/compare/v0.0.0...v1.0.0
```

---

## 7. Gestión de Ambientes

### 7.1 Ambientes Definidos

| Ambiente | Propósito | Branch | Deploy | URL |
|----------|-----------|--------|--------|-----|
| Development | Desarrollo local | `feature/*` | Manual | localhost:8000 |
| Testing | CI/CD testing | `develop` | Auto | test.api.skydata.com |
| Staging | Pre-producción | `release/*` | Manual | staging.api.skydata.com |
| Production | Producción | `main` | Manual | api.skydata.com |

### 7.2 Configuración por Ambiente

**Variables de Entorno:**

| Variable | Development | Testing | Staging | Production |
|----------|-------------|---------|---------|------------|
| ENVIRONMENT | development | testing | staging | production |
| DB_SECRET_NAME | dev-db-creds | test-db-creds | stg-db-creds | prod-db-creds |
| LOG_LEVEL | DEBUG | INFO | INFO | WARNING |

### 7.3 Promoción entre Ambientes

```
Development → Testing → Staging → Production
   (auto)      (auto)    (manual)   (manual)
```

**Criterios de Promoción:**

**Development → Testing:**
- Tests unitarios pasan
- Code review aprobado

**Testing → Staging:**
- Tests de integración pasan
- No hay bloqueadores abiertos

**Staging → Production:**
- Tests de sistema pasan
- Aprobación de Product Owner
- Sign-off de QA
- Checklist de release completo

---

## 8. Auditorías de Configuración

### 8.1 Tipos de Auditorías

| Tipo | Frecuencia | Responsable |
|------|------------|-------------|
| Auditoría Funcional | Cada release | Configuration Manager |
| Auditoría Física | Cada release | DevOps |
| Auditoría de Cumplimiento | Trimestral | QA Lead |

### 8.2 Checklist de Auditoría Funcional

```markdown
## Configuration Audit Checklist

### Identificación de CIs
- [ ] Todos los CIs están identificados
- [ ] Nomenclatura correcta
- [ ] Versiones actualizadas

### Control de Cambios
- [ ] Todos los cambios tienen CR asociado
- [ ] Aprobaciones documentadas
- [ ] Historial de cambios completo

### Versiones
- [ ] Tags de versión correctos
- [ ] SemVer seguido consistentemente
- [ ] Baselines identificadas

### Documentación
- [ ] Documentación actualizada
- [ ] Release notes completas
- [ ] CHANGELOG actualizado

### Trazabilidad
- [ ] Commits vinculados a issues
- [ ] Tests vinculados a requisitos
- [ ] Cambios trazables a CRs
```

---

## 9. Herramientas

### 9.1 Herramientas de CM

| Herramienta | Propósito | Uso |
|-------------|-----------|-----|
| Git | Control de versiones | Principal VCS |
| GitHub | Hosting, CI/CD, Issues | Repositorio central |
| Poetry | Gestión de dependencias | Versionamiento de libs |
| SAM CLI | Deploy IaC | Infraestructura |
| pytest | Testing | Validación |
| pre-commit | Hooks de calidad | Verificación local |

### 9.2 Integración Continua

**GitHub Actions Workflows:**

```yaml
# .github/workflows/ci.yml
name: CI

on:
  push:
    branches: [develop, main]
  pull_request:
    branches: [develop, main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Install dependencies
        run: poetry install
      - name: Run tests
        run: poetry run pytest
      - name: Coverage report
        run: poetry run pytest --cov=app
```

---

## 10. Métricas de CM

### 10.1 KPIs a Rastrear

| Métrica | Objetivo | Medición |
|---------|----------|----------|
| Tiempo de release | < 2 semanas | Días desde inicio de release branch |
| Lead time para cambios | < 3 días | Desde commit hasta producción |
| Defectos post-release | < 5 por release | Bugs en primeros 30 días |
| Rollback rate | < 5% | % de deploys revertidos |
| Test coverage | ≥ 80% | % de código cubierto |

---

## 11. Respaldo y Recuperación

### 11.1 Estrategia de Backup

**Repositorio:**
- GitHub automático (remoto)
- Clones locales de desarrolladores
- Backup mensual a S3

**Configuración:**
- AWS Secrets Manager (gestionado por AWS)
- Backup de samconfig.toml en repositorio

**Base de Datos:**
- RDS automated backups (gestionado separadamente)

### 11.2 Procedimiento de Recuperación

En caso de pérdida de código:
1. Restaurar desde GitHub
2. Si GitHub no disponible, usar backup de S3
3. Reconstruir desde último tag de producción

---

## 12. Cumplimiento y Mejora Continua

### 12.1 Revisión del Plan

- **Frecuencia:** Trimestral
- **Responsable:** Configuration Manager
- **Output:** Plan actualizado

### 12.2 Lecciones Aprendidas

Documentar en retrospectivas:
- Problemas de CM encontrados
- Mejoras al proceso
- Actualizaciones necesarias

---

## 13. Referencias y Apéndices

### Apéndice A: Glosario

- **CI (Configuration Item):** Elemento de configuración identificado
- **CCB (Change Control Board):** Comité de control de cambios
- **CR (Change Request):** Solicitud de cambio
- **Baseline:** Línea base de configuración aprobada

### Apéndice B: Plantillas

Ver carpeta: `docs/configuration-management/templates/`

---

**Aprobaciones:**

| Rol | Nombre | Firma | Fecha |
|-----|--------|-------|-------|
| Configuration Manager | | | |
| Tech Lead | | | |
| QA Lead | | | |

**Control de Versiones del Documento:**

| Versión | Fecha | Autor | Cambios |
|---------|-------|-------|---------|
| 1.0.0 | 2024-10-17 | Sky Data Team | Versión inicial |
