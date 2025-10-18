# Casos de Prueba - Sky Data Bogota API
## ISO/IEC/IEEE 29119-3:2013 - Test Cases

**Versión:** 1.0.0
**Fecha:** 2024-10-17

---

## 1. Casos de Prueba Unitarios

### TC-UNIT-SERVICE-001: Generación de GeoJSON Feature desde IoTStation

**Objetivo:** Verificar que se genera correctamente un GeoJSON Feature desde un modelo IoTStation

**Precondiciones:**
- Modelo IoTStation con datos válidos

**Datos de Entrada:**
```python
station = IoTStation(
    id=1,
    station_id="BOG-001",
    name="Estación Kennedy",
    latitude=4.7110,
    longitude=-74.0721,
    is_active=True
)
```

**Pasos:**
1. Crear instancia de IoTStation
2. Llamar a `GeoJSONService.station_to_feature(station)`
3. Verificar estructura del resultado

**Resultado Esperado:**
- Feature con tipo "Feature"
- Geometría tipo "Point" con coordenadas [longitude, latitude]
- Properties con todos los campos del modelo

**Criterios de Éxito:**
- ✓ Estructura GeoJSON válida
- ✓ Coordenadas en orden correcto [lon, lat]
- ✓ Todas las propiedades mapeadas

**Prioridad:** Alta
**Estado:** Implementado

---

### TC-UNIT-SERVICE-002: Generación de FeatureCollection vacía

**Objetivo:** Verificar manejo de lista vacía de estaciones

**Precondiciones:**
- Base de datos sin estaciones

**Pasos:**
1. Consultar estaciones con BD vacía
2. Llamar a `GeoJSONService.get_stations_geojson()`

**Resultado Esperado:**
```json
{
    "type": "FeatureCollection",
    "features": [],
    "metadata": {
        "total_stations": 0,
        "active_stations": 0
    }
}
```

**Criterios de Éxito:**
- ✓ No lanza excepciones
- ✓ Retorna FeatureCollection vacía válida
- ✓ Metadata correcta

**Prioridad:** Media

---

### TC-UNIT-CONFIG-001: Carga de configuración desde variables de entorno

**Objetivo:** Verificar que Settings carga correctamente variables de entorno

**Precondiciones:**
- Variables de entorno configuradas

**Datos de Entrada:**
```bash
export ENVIRONMENT=testing
export AWS_REGION=us-west-2
export DB_SECRET_NAME=test-secret
```

**Pasos:**
1. Importar `settings` de `app.core.config`
2. Verificar valores

**Resultado Esperado:**
- settings.ENVIRONMENT == "testing"
- settings.AWS_REGION == "us-west-2"
- settings.DB_SECRET_NAME == "test-secret"

**Criterios de Éxito:**
- ✓ Todas las variables cargadas correctamente
- ✓ Valores por defecto aplicados cuando no existe variable

**Prioridad:** Alta

---

### TC-UNIT-SCHEMA-001: Validación de GeoJSON Feature Schema

**Objetivo:** Verificar validación de Pydantic en GeoJSON schemas

**Datos de Entrada:**
```python
{
    "type": "Feature",
    "geometry": {
        "type": "Point",
        "coordinates": [-74.0721, 4.7110]
    },
    "properties": {
        "station_id": "BOG-001",
        "name": "Test Station",
        "is_active": True
    }
}
```

**Pasos:**
1. Crear instancia de `GeoJSONFeature` con datos
2. Validar que no lanza excepciones
3. Serializar a JSON

**Resultado Esperado:**
- Validación exitosa
- JSON válido generado

**Criterios de Éxito:**
- ✓ Sin errores de validación
- ✓ Tipos de datos correctos

**Prioridad:** Media

---

## 2. Casos de Prueba de Integración

### TC-INT-API-001: Health Check Endpoint

**Objetivo:** Verificar funcionamiento del endpoint de health check

**Precondiciones:**
- API ejecutándose
- Base de datos accesible

**Pasos:**
1. Enviar GET request a `/api/v1/health`
2. Verificar status code
3. Validar estructura de respuesta

**Resultado Esperado:**
```json
{
    "status": "healthy",
    "timestamp": "2024-10-17T...",
    "version": "1.0.0",
    "environment": "development",
    "database": "connected"
}
```

**Criterios de Éxito:**
- ✓ Status code 200
- ✓ database: "connected"
- ✓ Estructura JSON correcta

**Prioridad:** Crítica
**Tipo:** Smoke Test

---

### TC-INT-API-002: Obtener todas las estaciones (GeoJSON)

**Objetivo:** Verificar endpoint de consulta de estaciones

**Precondiciones:**
- BD con al menos 3 estaciones de prueba
- 2 activas, 1 inactiva

**Pasos:**
1. POST datos de prueba a BD
2. GET `/api/v1/stations/geojson?active_only=true`
3. Validar respuesta

**Resultado Esperado:**
- Status code: 200
- Content-Type: application/json
- FeatureCollection con 2 features
- metadata.total_stations: 2
- metadata.active_stations: 2

**Criterios de Éxito:**
- ✓ Solo estaciones activas retornadas
- ✓ Formato GeoJSON válido
- ✓ Coordenadas correctas

**Prioridad:** Alta

---

### TC-INT-API-003: Obtener estación por ID

**Objetivo:** Verificar endpoint de consulta individual

**Precondiciones:**
- Estación "BOG-TEST-001" existe en BD

**Pasos:**
1. GET `/api/v1/stations/BOG-TEST-001/geojson`
2. Validar respuesta

**Resultado Esperado:**
- Status code: 200
- GeoJSON Feature único
- properties.station_id: "BOG-TEST-001"

**Criterios de Éxito:**
- ✓ Estación correcta retornada
- ✓ Todos los campos presentes

**Prioridad:** Alta

---

### TC-INT-API-004: Estación no encontrada

**Objetivo:** Verificar manejo de estación inexistente

**Pasos:**
1. GET `/api/v1/stations/NONEXISTENT/geojson`

**Resultado Esperado:**
- Status code: 404
- Error message: "Station 'NONEXISTENT' not found"

**Criterios de Éxito:**
- ✓ Status code correcto
- ✓ Mensaje de error descriptivo

**Prioridad:** Media

---

### TC-INT-DB-001: Conexión a base de datos

**Objetivo:** Verificar establecimiento de conexión a PostgreSQL

**Precondiciones:**
- Credenciales en Secrets Manager (o .env para local)

**Pasos:**
1. Llamar a `get_database_url()`
2. Crear engine con `create_db_engine()`
3. Ejecutar query simple: `SELECT 1`

**Resultado Esperado:**
- Conexión exitosa
- Query retorna 1

**Criterios de Éxito:**
- ✓ Sin excepciones
- ✓ Conexión establecida

**Prioridad:** Crítica

---

### TC-INT-DB-002: Consulta con PostGIS

**Objetivo:** Verificar funcionalidad de PostGIS

**Precondiciones:**
- Extensión PostGIS instalada
- Tabla iot_stations creada

**Pasos:**
1. Insertar estación con coordenadas
2. Consultar usando ST_Distance
3. Validar resultados

**Resultado Esperado:**
- Consultas geoespaciales funcionan
- Resultados correctos

**Criterios de Éxito:**
- ✓ PostGIS operacional
- ✓ Geometrías correctas

**Prioridad:** Alta

---

### TC-INT-AWS-001: Recuperación de secreto de Secrets Manager

**Objetivo:** Verificar integración con AWS Secrets Manager

**Precondiciones:**
- Secreto "sky-data-db-credentials" existe en AWS
- Permisos IAM correctos

**Pasos:**
1. Llamar a `secrets_manager.get_database_credentials()`
2. Verificar que settings se actualiza

**Resultado Esperado:**
- Secreto recuperado exitosamente
- settings.DB_HOST, DB_USER, etc. poblados

**Criterios de Éxito:**
- ✓ Sin errores de AWS
- ✓ Credenciales cargadas

**Prioridad:** Alta
**Nota:** Usar mocks en ambiente de testing

---

## 3. Casos de Prueba de Sistema

### TC-SYS-E2E-001: Flujo completo de consulta de estaciones

**Objetivo:** Validar flujo end-to-end desde request hasta respuesta

**Escenario:**
1. Usuario solicita mapa de estaciones ambientales
2. Frontend hace GET a `/api/v1/stations/geojson`
3. API consulta BD
4. Genera GeoJSON
5. Retorna al frontend
6. Frontend renderiza mapa

**Pasos:**
1. Deploy completo en ambiente staging
2. Ejecutar request desde cliente HTTP
3. Medir tiempo de respuesta
4. Validar respuesta completa

**Resultado Esperado:**
- Tiempo de respuesta < 2 segundos
- GeoJSON válido retornado
- Todas las estaciones incluidas

**Criterios de Éxito:**
- ✓ Flujo completo funcional
- ✓ Performance aceptable
- ✓ Datos correctos

**Prioridad:** Crítica

---

### TC-SYS-PERF-001: Performance bajo carga

**Objetivo:** Verificar performance con múltiples requests concurrentes

**Configuración:**
- 100 usuarios concurrentes
- Duración: 5 minutos
- Endpoints: Health + Stations

**Métricas Esperadas:**
- p95 response time < 2s
- p99 response time < 5s
- Error rate < 1%
- Throughput > 50 req/s

**Herramientas:**
- Locust o Artillery

**Criterios de Éxito:**
- ✓ Todas las métricas dentro de rango
- ✓ Sin errores 5xx

**Prioridad:** Media

---

### TC-SYS-SEC-001: Security Headers

**Objetivo:** Verificar headers de seguridad

**Pasos:**
1. GET cualquier endpoint
2. Inspeccionar headers de respuesta

**Headers Esperados:**
- CORS configurado correctamente
- Content-Type: application/json

**Criterios de Éxito:**
- ✓ Headers de seguridad presentes
- ✓ CORS solo permite orígenes configurados

**Prioridad:** Alta

---

### TC-SYS-SEC-002: SQL Injection Prevention

**Objetivo:** Verificar protección contra SQL injection

**Pasos:**
1. Intentar SQL injection en parámetros
2. Ejemplo: `GET /api/v1/stations/'; DROP TABLE iot_stations;--/geojson`

**Resultado Esperado:**
- Request manejado de forma segura
- Sin ejecución de SQL malicioso
- Error 404 o 400

**Criterios de Éxito:**
- ✓ SQLAlchemy protege contra injection
- ✓ No hay efectos secundarios

**Prioridad:** Crítica

---

## 4. Casos de Prueba de Aceptación

### TC-ACC-REQ-001: Consulta de ubicaciones de estaciones para mapa

**Requisito:** REQ-FUNC-001

**Historia de Usuario:**
"Como desarrollador frontend, necesito obtener las ubicaciones de todas las estaciones activas en formato GeoJSON para renderizarlas en un mapa."

**Criterios de Aceptación:**
- Endpoint retorna GeoJSON FeatureCollection
- Solo estaciones activas incluidas
- Coordenadas en formato correcto [lon, lat]
- Información básica de cada estación incluida

**Pasos de Validación:**
1. Hacer request al endpoint
2. Validar formato GeoJSON con herramienta online
3. Verificar que se puede renderizar en Leaflet/Mapbox
4. Confirmar datos correctos

**Estado:** Por validar

---

### TC-ACC-REQ-002: Filtrado por tipo de estación

**Requisito:** REQ-FUNC-002

**Historia de Usuario:**
"Como usuario, quiero filtrar estaciones por tipo (calidad del aire, clima, ruido) para ver solo las relevantes."

**Criterios de Aceptación:**
- Parámetro `station_type` funcional
- Solo estaciones del tipo solicitado retornadas
- Valores válidos: air_quality, weather, noise

**Pasos de Validación:**
1. GET `/api/v1/stations/geojson?station_type=air_quality`
2. Verificar que solo retorna ese tipo
3. Probar con cada tipo válido

**Estado:** Por validar

---

### TC-ACC-REQ-003: Health check para monitoreo

**Requisito:** REQ-NFR-001

**Historia de Usuario:**
"Como DevOps, necesito un endpoint de health check para monitorear el estado del servicio."

**Criterios de Aceptación:**
- Endpoint `/api/v1/health` disponible
- Retorna estado de la base de datos
- Response time < 1 segundo
- Puede ser usado por CloudWatch/DataDog

**Pasos de Validación:**
1. Configurar monitor en CloudWatch
2. Verificar alertas funcionales
3. Simular caída de BD, verificar detección

**Estado:** Por validar

---

## 5. Matriz de Trazabilidad

| Caso de Prueba | Requisito | Componente | Prioridad | Estado |
|----------------|-----------|------------|-----------|---------|
| TC-UNIT-SERVICE-001 | REQ-FUNC-001 | GeoJSONService | Alta | ✓ |
| TC-UNIT-SERVICE-002 | REQ-FUNC-001 | GeoJSONService | Media | ✓ |
| TC-INT-API-001 | REQ-NFR-001 | Health Endpoint | Crítica | ✓ |
| TC-INT-API-002 | REQ-FUNC-001 | Stations Endpoint | Alta | ⧗ |
| TC-INT-API-003 | REQ-FUNC-003 | Stations Endpoint | Alta | ⧗ |
| TC-SYS-E2E-001 | REQ-FUNC-001 | Sistema Completo | Crítica | ⧗ |
| TC-SYS-PERF-001 | REQ-NFR-002 | Sistema Completo | Media | ☐ |
| TC-ACC-REQ-001 | REQ-FUNC-001 | API | Alta | ⧗ |

**Leyenda:**
- ✓ Implementado y pasando
- ⧗ Implementado, pendiente ejecución
- ☐ Pendiente implementación

---

## 6. Datos de Prueba

### Estaciones de Prueba

```python
TEST_STATIONS = [
    {
        "station_id": "BOG-TEST-001",
        "name": "Estación Prueba Kennedy",
        "latitude": 4.7110,
        "longitude": -74.0721,
        "altitude": 2640,
        "station_type": "air_quality",
        "is_active": True
    },
    {
        "station_id": "BOG-TEST-002",
        "name": "Estación Prueba Suba",
        "latitude": 4.7568,
        "longitude": -74.0789,
        "altitude": 2580,
        "station_type": "weather",
        "is_active": True
    },
    {
        "station_id": "BOG-TEST-003",
        "name": "Estación Inactiva",
        "latitude": 4.6097,
        "longitude": -74.0817,
        "altitude": 2625,
        "station_type": "noise",
        "is_active": False
    }
]
```

---

## 7. Comandos de Ejecución

```bash
# Ejecutar casos de prueba por nivel
poetry run pytest -m unit -v
poetry run pytest -m integration -v
poetry run pytest -m system -v
poetry run pytest -m acceptance -v

# Ejecutar caso específico
poetry run pytest tests/unit/test_services.py::test_station_to_feature -v

# Con reporte HTML
poetry run pytest --html=docs/testing/reports/test-report.html

# Cobertura
poetry run pytest --cov=app --cov-report=html
```

---

**Última Actualización:** 2024-10-17
**Próxima Revisión:** Cada sprint
