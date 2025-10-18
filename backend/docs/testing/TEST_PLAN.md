# Plan de Pruebas - Sky Data Bogota API
## ISO/IEC/IEEE 29119-3:2013 - Test Documentation

**Versión:** 1.0.0
**Fecha:** 2024-10-17
**Estado:** Aprobado

---

## 1. Introducción

### 1.1 Propósito
Este documento define el plan de pruebas para el sistema Sky Data Bogota API, siguiendo los estándares ISO/IEC/IEEE 29119 para pruebas de software.

### 1.2 Alcance
El plan cubre todas las actividades de prueba del backend API, incluyendo:
- Pruebas unitarias (Component Testing)
- Pruebas de integración (Integration Testing)
- Pruebas de sistema (System Testing)
- Pruebas de aceptación (Acceptance Testing)

### 1.3 Referencias
- ISO/IEC/IEEE 29119-1:2013 - Conceptos y definiciones
- ISO/IEC/IEEE 29119-2:2013 - Procesos de prueba
- ISO/IEC/IEEE 29119-3:2013 - Documentación de prueba
- ISO/IEC 12207:2017 - Procesos del ciclo de vida del software
- ISO/IEC/IEEE 24748:2018 - Gestión del ciclo de vida

---

## 2. Niveles de Prueba

### 2.1 Pruebas Unitarias (Component Testing)
**Objetivo:** Verificar el correcto funcionamiento de componentes individuales.

**Componentes a Probar:**
- Modelos de datos (`app/models/`)
- Servicios (`app/services/`)
- Utilidades de configuración (`app/core/`)
- Esquemas Pydantic (`app/schemas/`)

**Criterios de Cobertura:**
- Cobertura de código: ≥ 80%
- Cobertura de ramas: ≥ 75%
- Cobertura de funciones: ≥ 90%

**Herramientas:**
- pytest
- pytest-cov
- pytest-mock

### 2.2 Pruebas de Integración (Integration Testing)
**Objetivo:** Verificar la correcta interacción entre componentes.

**Integraciones a Probar:**
- API Endpoints + Servicios
- Servicios + Base de Datos
- API + AWS Secrets Manager
- SQLAlchemy + PostgreSQL/PostGIS

**Criterios de Éxito:**
- Todas las integraciones funcionan correctamente
- Manejo adecuado de errores
- Transacciones de BD correctas

### 2.3 Pruebas de Sistema (System Testing)
**Objetivo:** Validar el sistema completo en un ambiente similar a producción.

**Áreas a Probar:**
- Funcionalidad completa del API
- Desempeño y escalabilidad
- Seguridad y autenticación
- Manejo de errores
- Logging y monitoreo

**Criterios de Éxito:**
- Todos los casos de uso funcionan end-to-end
- Tiempo de respuesta < 2 segundos (p95)
- Sistema estable bajo carga

### 2.4 Pruebas de Aceptación (Acceptance Testing)
**Objetivo:** Validar que el sistema cumple con los requisitos del negocio.

**Escenarios a Probar:**
- Consulta de estaciones ambientales
- Generación de GeoJSON
- Health checks
- Integración con frontend

**Criterios de Aceptación:**
- Todos los requisitos funcionales implementados
- Rendimiento aceptable
- Usabilidad del API

---

## 3. Estrategia de Pruebas

### 3.1 Tipos de Pruebas

| Tipo | Nivel | Frecuencia | Automatización |
|------|-------|------------|----------------|
| Unitarias | Componente | Cada commit | 100% |
| Integración | Integración | Cada PR | 100% |
| Sistema | Sistema | Diario | 90% |
| Aceptación | Sistema | Cada release | 70% |
| Regresión | Todos | Antes de release | 100% |
| Humo | Sistema | Cada deploy | 100% |
| Seguridad | Sistema | Semanal | 80% |
| Rendimiento | Sistema | Cada release | 50% |

### 3.2 Entornos de Prueba

```
Development → Testing → Staging → Production
    ↓           ↓         ↓
  Unit       Integration System &
  Tests      Tests      Acceptance
```

**Ambientes:**
1. **Local Development**: Pruebas unitarias e integración
2. **Testing Environment**: Pruebas de integración automatizadas
3. **Staging Environment**: Pruebas de sistema y aceptación
4. **Production**: Smoke tests post-deployment

---

## 4. Recursos

### 4.1 Herramientas de Prueba

**Framework de Testing:**
```toml
pytest = "^8.3.3"
pytest-asyncio = "^0.24.0"
pytest-cov = "^5.0.0"
pytest-html = "^4.1.1"
pytest-xdist = "^3.6.1"  # Parallel testing
pytest-mock = "^3.14.0"
```

**Herramientas de Calidad:**
```toml
coverage = "^7.6.4"
bandit = "^1.7.10"      # Security testing
faker = "^30.8.2"       # Test data generation
factory-boy = "^3.3.1"  # Test fixtures
```

### 4.2 Equipo de Pruebas

| Rol | Responsabilidad |
|-----|-----------------|
| Desarrolladores | Pruebas unitarias e integración |
| QA Lead | Plan de pruebas y estrategia |
| QA Engineers | Pruebas de sistema y aceptación |
| DevOps | Automatización y CI/CD |

---

## 5. Casos de Prueba

### 5.1 Estructura de Casos de Prueba

Ubicación: `tests/`

```
tests/
├── unit/                    # Pruebas unitarias
│   ├── test_models.py
│   ├── test_services.py
│   ├── test_schemas.py
│   └── test_core.py
├── integration/             # Pruebas de integración
│   ├── test_api_endpoints.py
│   ├── test_database.py
│   └── test_aws_integration.py
├── system/                  # Pruebas de sistema
│   ├── test_end_to_end.py
│   ├── test_performance.py
│   └── test_security.py
└── acceptance/              # Pruebas de aceptación
    ├── test_user_scenarios.py
    └── test_business_requirements.py
```

### 5.2 Identificación de Casos de Prueba

Formato: `TC-[NIVEL]-[COMPONENTE]-[NUMERO]`

Ejemplos:
- `TC-UNIT-SERVICE-001`: Prueba unitaria de servicio GeoJSON
- `TC-INT-API-001`: Prueba de integración de endpoints
- `TC-SYS-E2E-001`: Prueba de sistema end-to-end
- `TC-ACC-REQ-001`: Prueba de aceptación de requisito

---

## 6. Criterios de Entrada y Salida

### 6.1 Criterios de Entrada

**Para Iniciar Pruebas:**
- [ ] Código completo y revisado (code review)
- [ ] Documentación técnica actualizada
- [ ] Entorno de pruebas configurado
- [ ] Datos de prueba preparados
- [ ] Build exitoso sin errores

### 6.2 Criterios de Salida

**Para Completar Fase de Pruebas:**
- [ ] Cobertura de código ≥ 80%
- [ ] Todos los tests críticos pasan
- [ ] No hay defectos críticos abiertos
- [ ] Defectos mayores < 5
- [ ] Reporte de pruebas generado
- [ ] Aprobación del QA Lead

---

## 7. Gestión de Defectos

### 7.1 Clasificación de Defectos

| Severidad | Descripción | SLA |
|-----------|-------------|-----|
| Crítica | Sistema no funcional, pérdida de datos | 24h |
| Alta | Funcionalidad principal afectada | 48h |
| Media | Funcionalidad secundaria afectada | 1 semana |
| Baja | Mejoras, UI/UX | 2 semanas |

### 7.2 Ciclo de Vida del Defecto

```
Nuevo → Asignado → En Progreso → Resuelto → Verificado → Cerrado
                                      ↓
                                  Reabierto
```

---

## 8. Reportes de Prueba

### 8.1 Reportes Generados

**Automáticos:**
- Reporte HTML de pytest: `docs/testing/reports/test-report.html`
- Reporte de cobertura: `docs/testing/reports/coverage/index.html`
- Reporte XML (CI/CD): `docs/testing/reports/coverage.xml`

**Manuales:**
- Resumen semanal de pruebas
- Reporte de defectos
- Reporte de regresión
- Reporte final de release

### 8.2 Métricas de Prueba

**Métricas a Rastrear:**
- Cobertura de código (%)
- Número de casos de prueba ejecutados
- Tasa de éxito de pruebas (%)
- Número de defectos por severidad
- Tiempo promedio de ejecución de pruebas
- Deuda técnica

---

## 9. Riesgos y Mitigación

### 9.1 Riesgos Identificados

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|--------------|---------|------------|
| Falta de datos de prueba | Media | Alto | Usar Faker y Factory Boy |
| Ambiente inestable | Baja | Alto | Docker containers, IaC |
| Cobertura insuficiente | Media | Medio | Code review + CI gates |
| Integración AWS fallos | Media | Alto | Mocks para desarrollo |

---

## 10. Cronograma

### 10.1 Timeline de Pruebas

| Fase | Duración | Actividades |
|------|----------|-------------|
| Preparación | 1 semana | Setup, configuración, datos |
| Pruebas Unitarias | Continuo | Con cada desarrollo |
| Pruebas Integración | 2 días | Por cada sprint |
| Pruebas Sistema | 3 días | Final de sprint |
| Pruebas Aceptación | 2 días | Pre-release |
| Regresión | 1 día | Pre-release |

---

## 11. Aprobaciones

| Rol | Nombre | Firma | Fecha |
|-----|--------|-------|-------|
| QA Lead | | | |
| Tech Lead | | | |
| Product Owner | | | |

---

## 12. Control de Cambios

| Versión | Fecha | Autor | Cambios |
|---------|-------|-------|---------|
| 1.0.0 | 2024-10-17 | Sky Data Team | Versión inicial |

---

## Anexos

### A. Referencias a Casos de Prueba
Ver: `docs/testing/TEST_CASES.md`

### B. Configuración de Herramientas
Ver: `pyproject.toml` - sección `[tool.pytest.ini_options]`

### C. Comandos de Ejecución

```bash
# Todas las pruebas
poetry run pytest

# Por nivel
poetry run pytest -m unit
poetry run pytest -m integration
poetry run pytest -m system
poetry run pytest -m acceptance

# Con cobertura
poetry run pytest --cov=app --cov-report=html

# Paralelo
poetry run pytest -n auto
```
