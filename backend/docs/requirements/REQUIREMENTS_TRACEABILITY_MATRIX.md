# Matriz de Trazabilidad de Requisitos
## ISO/IEC/IEEE 24748 - Requirements Traceability

**Proyecto:** Sky Data Bogota API
**Versión:** 1.0.0
**Fecha:** 2024-10-17

---

## 1. Propósito

Este documento establece la trazabilidad entre requisitos, diseño, implementación y pruebas,
cumpliendo con ISO/IEC/IEEE 24748 para gestión del ciclo de vida del sistema.

---

## 2. Requisitos Funcionales

### REQ-FUNC-001: Consulta de Estaciones como GeoJSON

**Descripción:** El sistema debe proporcionar un endpoint que retorne todas las estaciones de monitoreo ambiental en formato GeoJSON.

**Prioridad:** Alta
**Estado:** Implementado

**Criterios de Aceptación:**
- Endpoint RESTful disponible
- Formato GeoJSON válido (RFC 7946)
- Coordenadas en orden [longitude, latitude]
- Metadatos de estaciones incluidos

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Diseño** | DESIGN-001 | Servicio GeoJSONService | ✓ Implementado |
| **Código** | `app/services/geojson_service.py` | Clase GeoJSONService | ✓ |
| **Código** | `app/api/v1/endpoints/stations.py` | Endpoint GET /stations/geojson | ✓ |
| **Esquema** | `app/schemas/geojson.py` | GeoJSONFeatureCollection | ✓ |
| **Tests** | TC-UNIT-SERVICE-001 | Test generación Feature | ✓ |
| **Tests** | TC-INT-API-002 | Test endpoint estaciones | ⧗ |
| **Tests** | TC-ACC-REQ-001 | Aceptación GeoJSON | ⧗ |

**Relaciones:**
- Depende de: REQ-NFR-003 (Base de datos)
- Relacionado con: REQ-FUNC-002 (Filtros)

---

### REQ-FUNC-002: Filtrado de Estaciones

**Descripción:** El sistema debe permitir filtrar estaciones por estado (activo/inactivo) y tipo de estación.

**Prioridad:** Media
**Estado:** Implementado

**Criterios de Aceptación:**
- Parámetro `active_only` funcional
- Parámetro `station_type` funcional
- Valores válidos: air_quality, weather, noise
- Filtros combinables

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Diseño** | DESIGN-001 | GeoJSONService.get_stations_geojson() | ✓ |
| **Código** | `app/services/geojson_service.py` | Parámetros de filtrado | ✓ |
| **Código** | `app/api/v1/endpoints/stations.py` | Query parameters | ✓ |
| **Tests** | TC-INT-API-002 | Test filtro active_only | ⧗ |
| **Tests** | TC-ACC-REQ-002 | Aceptación filtros | ⧗ |

---

### REQ-FUNC-003: Consulta de Estación Individual

**Descripción:** El sistema debe permitir consultar una estación específica por su ID.

**Prioridad:** Alta
**Estado:** Implementado

**Criterios de Aceptación:**
- Endpoint con parámetro station_id
- Retorna 404 si no existe
- GeoJSON Feature individual

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Diseño** | DESIGN-001 | get_station_by_id_geojson() | ✓ |
| **Código** | `app/services/geojson_service.py` | Método de búsqueda | ✓ |
| **Código** | `app/api/v1/endpoints/stations.py` | GET /{station_id}/geojson | ✓ |
| **Tests** | TC-INT-API-003 | Test consulta individual | ⧗ |
| **Tests** | TC-INT-API-004 | Test 404 no encontrado | ⧗ |

---

### REQ-FUNC-004: Health Check

**Descripción:** El sistema debe proporcionar un endpoint de health check para monitoreo.

**Prioridad:** Crítica
**Estado:** Implementado

**Criterios de Aceptación:**
- Endpoint `/api/v1/health`
- Verifica conexión a BD
- Response time < 1 segundo
- Información de versión incluida

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Diseño** | DESIGN-002 | Health endpoint design | ✓ |
| **Código** | `app/api/v1/endpoints/health.py` | Health check endpoint | ✓ |
| **Esquema** | `app/schemas/health.py` | HealthCheck schema | ✓ |
| **Tests** | TC-INT-API-001 | Test health check | ✓ |
| **Tests** | TC-ACC-REQ-003 | Aceptación monitoring | ⧗ |

---

## 3. Requisitos No Funcionales

### REQ-NFR-001: Performance

**Descripción:** El sistema debe responder a las consultas en tiempo razonable.

**Prioridad:** Alta
**Estado:** Implementado

**Criterios de Aceptación:**
- p95 response time < 2 segundos
- p99 response time < 5 segundos
- Health check < 1 segundo

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Diseño** | DESIGN-003 | Optimización de queries | ✓ |
| **Código** | `app/db/session.py` | Connection pooling (NullPool) | ✓ |
| **Código** | `app/services/geojson_service.py` | Query optimization | ✓ |
| **Tests** | TC-SYS-PERF-001 | Performance testing | ☐ |
| **Infra** | `template.yaml` | Lambda memory: 512MB | ✓ |

---

### REQ-NFR-002: Escalabilidad

**Descripción:** El sistema debe escalar automáticamente según la carga.

**Prioridad:** Alta
**Estado:** Implementado

**Criterios de Aceptación:**
- Soporte para 100+ usuarios concurrentes
- Auto-scaling en Lambda
- Sin degradación bajo carga

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Diseño** | DESIGN-004 | Arquitectura serverless | ✓ |
| **Infra** | `template.yaml` | AWS Lambda deployment | ✓ |
| **Infra** | API Gateway | Auto-scaling | ✓ |
| **Tests** | TC-SYS-PERF-001 | Load testing | ☐ |

---

### REQ-NFR-003: Seguridad de Datos

**Descripción:** Las credenciales de base de datos deben almacenarse de forma segura.

**Prioridad:** Crítica
**Estado:** Implementado

**Criterios de Aceptación:**
- Uso de AWS Secrets Manager
- Sin credenciales en código
- Conexiones encriptadas a BD

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Diseño** | DESIGN-005 | Secrets Manager integration | ✓ |
| **Código** | `app/core/secrets.py` | SecretsManager class | ✓ |
| **Código** | `app/db/session.py` | Secure connections | ✓ |
| **Infra** | `template.yaml` | IAM policies | ✓ |
| **Tests** | TC-INT-AWS-001 | Test secrets retrieval | ⧗ |
| **Tests** | TC-SYS-SEC-001 | Security headers | ⧗ |

---

### REQ-NFR-004: Disponibilidad

**Descripción:** El sistema debe estar disponible 99.9% del tiempo.

**Prioridad:** Alta
**Estado:** Implementado

**Criterios de Aceptación:**
- Uptime 99.9%
- Failover automático
- Health monitoring

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Diseño** | DESIGN-006 | Multi-AZ deployment | ⧗ |
| **Infra** | AWS Lambda | Multi-AZ by default | ✓ |
| **Código** | Health endpoint | Monitoring ready | ✓ |
| **Monitor** | CloudWatch | Alarms configured | ⧗ |

---

### REQ-NFR-005: Mantenibilidad

**Descripción:** El código debe ser mantenible y seguir estándares de calidad.

**Prioridad:** Media
**Estado:** Implementado

**Criterios de Aceptación:**
- Cobertura de tests ≥ 80%
- Documentación completa
- Code quality checks

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Código** | Estructura modular | Separación de concerns | ✓ |
| **Docs** | README.md | Documentación completa | ✓ |
| **Docs** | Docstrings | Código documentado | ✓ |
| **Config** | `pyproject.toml` | Quality tools config | ✓ |
| **Tests** | pytest coverage | Coverage ≥ 80% | ⧗ |
| **CI** | pre-commit hooks | Code quality | ✓ |

---

### REQ-NFR-006: Cumplimiento de Estándares

**Descripción:** El proyecto debe cumplir con normas ISO aplicables.

**Prioridad:** Alta
**Estado:** Implementado

**Criterios de Aceptación:**
- ISO 12207: Procesos de ciclo de vida
- ISO 24748: Gestión del ciclo de vida
- ISO 29119: Testing

**Trazabilidad:**

| Elemento | ID | Descripción | Estado |
|----------|----|-------------|--------|
| **Docs** | TEST_PLAN.md | ISO 29119 compliance | ✓ |
| **Docs** | TEST_CASES.md | Test documentation | ✓ |
| **Docs** | CONFIGURATION_MANAGEMENT_PLAN.md | ISO 12207 | ✓ |
| **Docs** | Esta matriz | ISO 24748 traceability | ✓ |
| **Config** | pyproject.toml | Test markers ISO 29119 | ✓ |

---

## 4. Matriz Consolidada

| Req ID | Requisito | Prioridad | Diseño | Código | Tests | Infra | Estado |
|--------|-----------|-----------|--------|--------|-------|-------|--------|
| REQ-FUNC-001 | GeoJSON Stations | Alta | ✓ | ✓ | ⧗ | ✓ | 90% |
| REQ-FUNC-002 | Filtros | Media | ✓ | ✓ | ⧗ | - | 80% |
| REQ-FUNC-003 | Get by ID | Alta | ✓ | ✓ | ⧗ | - | 80% |
| REQ-FUNC-004 | Health Check | Crítica | ✓ | ✓ | ✓ | ✓ | 100% |
| REQ-NFR-001 | Performance | Alta | ✓ | ✓ | ☐ | ✓ | 75% |
| REQ-NFR-002 | Escalabilidad | Alta | ✓ | - | ☐ | ✓ | 75% |
| REQ-NFR-003 | Seguridad | Crítica | ✓ | ✓ | ⧗ | ✓ | 90% |
| REQ-NFR-004 | Disponibilidad | Alta | ⧗ | ✓ | - | ⧗ | 60% |
| REQ-NFR-005 | Mantenibilidad | Media | ✓ | ✓ | ⧗ | ✓ | 85% |
| REQ-NFR-006 | Cumplimiento ISO | Alta | ✓ | ✓ | ✓ | - | 100% |

**Leyenda:**
- ✓ Completo
- ⧗ En progreso / Pendiente ejecución
- ☐ No iniciado
- - No aplica

---

## 5. Trazabilidad Bidireccional

### 5.1 De Requisitos a Tests

| Requisito | Casos de Prueba |
|-----------|-----------------|
| REQ-FUNC-001 | TC-UNIT-SERVICE-001, TC-UNIT-SERVICE-002, TC-INT-API-002, TC-ACC-REQ-001 |
| REQ-FUNC-002 | TC-INT-API-002, TC-ACC-REQ-002 |
| REQ-FUNC-003 | TC-INT-API-003, TC-INT-API-004 |
| REQ-FUNC-004 | TC-INT-API-001, TC-ACC-REQ-003 |
| REQ-NFR-001 | TC-SYS-PERF-001 |
| REQ-NFR-003 | TC-INT-AWS-001, TC-SYS-SEC-001, TC-SYS-SEC-002 |

### 5.2 De Código a Requisitos

| Componente | Requisitos Implementados |
|------------|--------------------------|
| `app/services/geojson_service.py` | REQ-FUNC-001, REQ-FUNC-002, REQ-FUNC-003 |
| `app/api/v1/endpoints/stations.py` | REQ-FUNC-001, REQ-FUNC-002, REQ-FUNC-003 |
| `app/api/v1/endpoints/health.py` | REQ-FUNC-004, REQ-NFR-004 |
| `app/core/secrets.py` | REQ-NFR-003 |
| `app/db/session.py` | REQ-NFR-001, REQ-NFR-003 |
| `template.yaml` | REQ-NFR-002, REQ-NFR-004 |

---

## 6. Métricas de Trazabilidad

| Métrica | Valor | Objetivo | Estado |
|---------|-------|----------|--------|
| Requisitos con diseño | 10/10 | 100% | ✓ |
| Requisitos con código | 10/10 | 100% | ✓ |
| Requisitos con tests | 7/10 | 100% | ⧗ |
| Tests vinculados a requisitos | 12/15 | 100% | ⧗ |
| Cobertura de código | ~60% | ≥80% | ⧗ |

---

## 7. Impacto de Cambios

### Análisis de Dependencias

**Si cambia REQ-FUNC-001:**
- Afecta: DESIGN-001, GeoJSONService, endpoints, 4 casos de prueba
- Riesgo: Alto
- Requiere: Aprobación CCB

**Si cambia REQ-NFR-003:**
- Afecta: SecretsManager, configuración AWS, 3 casos de prueba
- Riesgo: Crítico
- Requiere: Security review + CCB

---

## 8. Requisitos Pendientes

| ID | Requisito | Prioridad | Planeado para |
|----|-----------|-----------|---------------|
| REQ-FUNC-005 | Crear estación | Media | v1.1.0 |
| REQ-FUNC-006 | Actualizar estación | Media | v1.1.0 |
| REQ-FUNC-007 | Consultar mediciones | Alta | v1.2.0 |
| REQ-NFR-007 | Autenticación | Alta | v1.2.0 |
| REQ-NFR-008 | Rate limiting | Media | v1.3.0 |

---

## 9. Control de Cambios

### Historial de Actualizaciones

| Versión | Fecha | Cambios | Autor |
|---------|-------|---------|-------|
| 1.0.0 | 2024-10-17 | Versión inicial - Release v1.0.0 | Sky Data Team |

### Proceso de Actualización

1. Nuevo requisito identificado → Agregar a sección de Requisitos Pendientes
2. Requisito aprobado → Actualizar matriz con diseño planificado
3. Diseño completado → Actualizar trazabilidad a diseño
4. Código implementado → Actualizar trazabilidad a código
5. Tests creados → Actualizar trazabilidad a tests
6. Tests ejecutados exitosamente → Marcar requisito como completado

---

## 10. Referencias

- **Requisitos Detallados:** `docs/requirements/REQUIREMENTS_SPECIFICATION.md` (por crear)
- **Documentos de Diseño:** `docs/design/` (por crear)
- **Casos de Prueba:** `docs/testing/TEST_CASES.md`
- **Plan de Pruebas:** `docs/testing/TEST_PLAN.md`

---

**Aprobaciones:**

| Rol | Nombre | Firma | Fecha |
|-----|--------|-------|-------|
| Product Owner | | | |
| Tech Lead | | | |
| QA Lead | | | |

