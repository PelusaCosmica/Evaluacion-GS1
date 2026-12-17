# Evaluación GS1

API para la gestión de inventario de productos y categorías 

## Arquitectura

| Servicio | Contenedor | Imagen / Base | Puerto | Red |
| Base de datos | `sqlserver-gs1` | `mcr.microsoft.com/mssql/server:2022-latest` | `1433/tcp` | Red interna de Docker |
| API REST | `api-gs1` | Python 3.13 + FastAPI + Uvicorn | `8080:8080` (expuesto) | Red interna de Docker |

- Persistencia: Volumen de Docker (`mssql_data`) para conservar los datos de SQL Server.
- Seguridad:
  - El puerto `1433` de SQL Server no está expuesto al host, por lo que, solo `api-gs1` puede comunicarse con la base de datos.
  - La API se ejecuta con un usuario no privilegiado `apiuser` en una máquina virtual Ubuntu.
  - Las credenciales se gestionan mediante variables de entorno en `.env` (excluido de Git).

## Requisitos previos

- Ubuntu.
- Docker Engine y el plugin de Docker Compose instalados.
- Git y `curl`.

## Despliegue paso a paso

### 1. Clonar el repositorio

```bash
cd /opt
sudo git clone https://github.com/PelusaCosmica/Evaluacion-GS1.git Evaluacion-GS1
sudo chown -R $USER:$USER /opt/Evaluacion-GS1
sudo chmod -R 750 /opt/Evaluacion-GS1
cd /opt/Evaluacion-GS1
```

### 2. Configurar variables de entorno

Copiar la plantilla `.env.example` a `.env` y definir la contraseña de SQL Server:

```bash
cp .env.example .env
nano .env
```

Se debe definir:

```env
DB_HOST=db
DB_PORT=1433
DB_USER=sa
DB_PASSWORD="Contraseña"
DB_NAME=AlmacenGS1
```

### 3. Construir y levantar los contenedores

```bash
docker compose up -d --build
```

Verificar que ambos servicios estén activos y que solo la API tenga el puerto expuesto hacia el exterior:

```bash
docker compose ps
```

- `api-gs1`: `Up`, `0.0.0.0:8080->8080/tcp`
- `sqlserver-gs1`: `Up`, `1433/tcp` 

### 4. Inicializar la base de datos (`AlmacenGS1`)

Ejecutar los scripts de schema y seed iniciales para cargar la base de datos:

```bash
# Crear la base de datos y las tablas
docker exec -i sqlserver-gs1 /opt/mssql-tools18/bin/sqlcmd \
  -S localhost -U sa -P '<Contraseña>' -C < database/schema.sql

# Cargar los datos de prueba en AlmacenGS1
docker exec -i sqlserver-gs1 /opt/mssql-tools18/bin/sqlcmd \
  -S localhost -U sa -P '<Contraseña>' -C -d AlmacenGS1 < database/seed.sql
```

## Pruebas de verificación

### 1. Verificar conexión de la API y conexión a la base de datos

```bash
curl http://localhost:8080/health
```

Salida esperada:

```json
{"status":"ok","database":"connected"}
```

### 2. Listar productos activos

```bash
curl http://localhost:8080/productos
```

### 3. Cantidad de productos activos por categoría

```bash
curl http://localhost:8080/categorias/activos
```

### 4. Crear un nuevo producto

```bash
curl -X POST http://localhost:8080/productos \
  -H "Content-Type: application/json" \
  -d '{"codigo": 9999, "id_categoria": 1, "nombre": "Prueba Verificacion", "stock": 10}'
```

Salida esperada:

```json
{"id_producto":17,"mensaje":"Producto creado correctamente"}
```

### 5. Desactivar un producto

```bash
curl -X PATCH http://localhost:8080/productos/17/desactivar
```

Salida esperada:

```json
{"id_producto":17,"activo":0,"mensaje":"Se ha desactivado el producto"}
```