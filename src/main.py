import os
import pymssql
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="API AlmacenGS1", version="1.0.0")


def conectar():
    return pymssql.connect(
        server=os.getenv("DB_HOST", "db"),
        port=int(os.getenv("DB_PORT", "1433")),
        user=os.getenv("DB_USER", "sa"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "AlmacenGS1"),
        as_dict=True,
    )


class AgregarProducto(BaseModel):
    codigo: int = Field(..., gt=0)
    id_categoria: int = Field(..., gt=0)
    nombre: str = Field(..., min_length=1, max_length=50)
    stock: int = Field(0, ge=0)


@app.get("/health")
def health():
    try:
        with conectar() as conect:
            with conect.cursor() as cursor:
                cursor.execute("SELECT 1 AS ok")
                cursor.fetchone()
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Error al conectar a la base de datos: {str(e)}")


@app.get("/productos")
def productos_activos():
    query = """
        SELECT p.id_producto, p.codigo, p.nombre AS producto, p.stock, c.nombre AS categoria
        FROM producto p
        INNER JOIN categoria c ON p.id_categoria = c.id_categoria
        WHERE p.activo = 1
        ORDER BY c.nombre, p.nombre;
    """
    with conectar() as conect:
        with conect.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()


@app.get("/categorias/activos")
def cant_produtos_categoria():
    query = """
        SELECT c.id_categoria, c.nombre, COUNT(p.id_producto) AS cantidad_activos
        FROM categoria c
        LEFT JOIN producto p ON c.id_categoria = p.id_categoria AND p.activo = 1
        GROUP BY c.id_categoria, c.nombre
        ORDER BY cantidad_activos DESC;
    """
    with conectar() as conect:
        with conect.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()


@app.post("/productos", status_code=201)
def crear_producto(producto: AgregarProducto):
    query = """
        INSERT INTO producto (codigo, id_categoria, nombre, stock, activo)
        OUTPUT INSERTED.id_producto
        VALUES (%s, %s, %s, %s, 1);
    """
    try:
        with conectar() as conect:
            with conect.cursor() as cursor:
                cursor.execute(
                    query,
                    (producto.codigo, producto.id_categoria, producto.nombre, producto.stock),
                )
                nuevo_id = cursor.fetchone()["id_producto"]
                conect.commit()
        return {"id_producto": nuevo_id, "mensaje": "Producto creado correctamente"}
    except pymssql.IntegrityError as e:
        raise HTTPException(status_code=400, detail=f"Error: código duplicado o categoría inexistente {str(e)}")


@app.patch("/productos/{id_producto}/desactivar")
def desactivar_producto(id_producto: int):
    query = """
        UPDATE producto
        SET activo = 0
        WHERE id_producto = %s AND activo = 1;
    """
    with conectar() as conect:
        with conect.cursor() as cursor:
            cursor.execute(query, (id_producto,))
            filas = cursor.rowcount
            conect.commit()
    if filas == 0:
        raise HTTPException(status_code=404, detail="El producto no se encuentra o ya está desactivado")
    return {"id_producto": id_producto, "activo": 0, "mensaje": "Se ha desactivado el producto"}