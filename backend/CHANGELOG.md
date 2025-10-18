# Changelog

Todos los cambios notables en este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planeado
- Endpoints para datos de mediciones ambientales
- Autenticación y autorización
- Rate limiting
- Caching con Redis

## [1.0.0] - 2024-10-17

### Añadido
- Estructura inicial del proyecto siguiendo ISO 12207
- Implementación de API REST con FastAPI
- Endpoint de health check (`/api/v1/health`)
- Endpoints GeoJSON para estaciones IoT:
  - `GET /api/v1/stations/geojson` - Obtener todas las estaciones
  - `GET /api/v1/stations/{station_id}/geojson` - Obtener estación individual
- Integración con AWS Secrets Manager para credenciales de BD
- Soporte para PostgreSQL con extensión PostGIS
- Modelo de datos `IoTStation` con soporte geoespacial
- Servicio `GeoJSONService` para generación de features
- Adaptador Mangum para despliegue en AWS Lambda
- Template SAM para infraestructura como código
- Gestión de dependencias con Poetry
- Configuración de testing siguiendo ISO 29119:
  - Estructura de tests por niveles (unit, integration, system, acceptance)
  - Plan de pruebas completo
  - Casos de prueba documentados
  - Configuración de pytest con cobertura
- Documentación de gestión de configuración (ISO 12207)
- CORS configurado para frontend
- Logging estructurado
- Optimización para AWS Lambda (NullPool, connection management)

### Documentación
- README.md con guía completa de instalación y despliegue
- Plan de pruebas (TEST_PLAN.md) siguiendo ISO 29119
- Casos de prueba (TEST_CASES.md)
- Plan de gestión de configuración siguiendo ISO 12207
- Makefile con comandos útiles
- Documentación de API con OpenAPI/Swagger

### Infraestructura
- Template SAM para despliegue en AWS Lambda
- Configuración para múltiples ambientes (dev, staging, prod)
- Integración con API Gateway
- Políticas IAM para acceso a Secrets Manager
- CloudWatch Logs configurado

### Herramientas de Desarrollo
- Poetry para gestión de dependencias
- Black para formateo de código
- Flake8 para linting
- MyPy para type checking
- Pytest para testing
- Pre-commit hooks (configurables)
- Bandit para security scanning

### Cumplimiento de Normas
- ✓ ISO/IEC 12207:2017 - Procesos del ciclo de vida del software
- ✓ ISO/IEC/IEEE 24748:2018 - Gestión del ciclo de vida
- ✓ ISO/IEC/IEEE 29119:2013 - Testing de software

## [0.1.0] - 2024-10-17

### Añadido
- Inicialización del proyecto
- Estructura de directorios base

---

## Tipos de Cambios

- **Añadido** para nuevas funcionalidades
- **Cambiado** para cambios en funcionalidad existente
- **Obsoleto** para funcionalidades que serán removidas
- **Removido** para funcionalidades removidas
- **Corregido** para corrección de bugs
- **Seguridad** para vulnerabilidades

---

[Unreleased]: https://github.com/skydata/api/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/skydata/api/releases/tag/v1.0.0
[0.1.0]: https://github.com/skydata/api/releases/tag/v0.1.0
