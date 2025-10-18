# Quick Start Guide - Sky Data Bogota API

Guía rápida para comenzar a trabajar con el proyecto en **5 minutos**.

## ⚡ Setup Rápido (Desarrollo Local)

### 1. Prerrequisitos Mínimos

```bash
# Verificar Python 3.11+
python --version

# Instalar Poetry (si no lo tienes)
curl -sSL https://install.python-poetry.org | python3 -
```

### 2. Clonar e Instalar

```bash
# Clonar repositorio
git clone <repository-url>
cd sky_data_bogota/backend

# Instalar dependencias (automáticamente instala Poetry si falta)
make dev
```

### 3. Configurar Variables de Entorno

```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar .env con tus valores
# Para desarrollo local, puedes usar valores de prueba
```

### 4. Ejecutar la Aplicación

```bash
# Opción A: Con uvicorn (recomendado para desarrollo)
make local-uvicorn

# Opción B: Con SAM (simula Lambda)
make local
```

**¡Listo!** La API está corriendo en:
- http://localhost:8000
- Documentación: http://localhost:8000/docs

## 🧪 Ejecutar Tests

```bash
# Todos los tests
make test

# Con cobertura
make test-cov
```

## 📝 Comandos Esenciales

```bash
make help              # Ver todos los comandos disponibles
make dev               # Instalar dependencias de desarrollo
make local-uvicorn     # Ejecutar API localmente
make test              # Ejecutar tests
make lint              # Verificar calidad de código
make format            # Formatear código
```

## 📚 Próximos Pasos

1. **Leer la documentación completa**: [README.md](README.md)
2. **Revisar endpoints**: http://localhost:8000/docs
3. **Ver plan de pruebas**: [docs/testing/TEST_PLAN.md](docs/testing/TEST_PLAN.md)
4. **Entender cumplimiento ISO**: [docs/ISO_COMPLIANCE.md](docs/ISO_COMPLIANCE.md)

## 🚢 Desplegar a AWS (Opcional)

```bash
# 1. Configurar AWS CLI
aws configure

# 2. Crear secreto de base de datos
aws secretsmanager create-secret \
    --name sky-data-db-credentials \
    --secret-string '{"host":"localhost","port":"5432","username":"postgres","password":"password","dbname":"sky_data_bogota"}'

# 3. Build y deploy
make build
sam deploy --guided
```

## ❓ Problemas Comunes

### Poetry no encontrado
```bash
# Agregar Poetry al PATH
export PATH="$HOME/.local/bin:$PATH"
```

### Puerto 8000 ocupado
```bash
# Usar otro puerto
poetry run uvicorn app.main:app --reload --port 8001
```

## 📖 Documentación

- **README Completo**: [README.md](README.md)
- **Cumplimiento ISO**: [docs/ISO_COMPLIANCE.md](docs/ISO_COMPLIANCE.md)
- **Plan de Pruebas**: [docs/testing/TEST_PLAN.md](docs/testing/TEST_PLAN.md)
- **Gestión de Configuración**: [docs/configuration-management/CONFIGURATION_MANAGEMENT_PLAN.md](docs/configuration-management/CONFIGURATION_MANAGEMENT_PLAN.md)

---

**¿Necesitas ayuda?** Consulta el [README.md](README.md) completo o el sistema de issues del repositorio.
