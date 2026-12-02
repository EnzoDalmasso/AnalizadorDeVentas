from fastapi import FastAPI
from pydantic import BaseModel

from db import obtener_conexion
from reportes import SQL_TOTAL_POR_CATEGORIA, SQL_TOTAL_POR_PRODUCTO

app = FastAPI(title="Analizador de ventas")


class TotalPorProducto(BaseModel):
    producto: str
    total: float


class TotalPorCategoria(BaseModel):
    categoria: str
    total: float

@app.get("/salud")
def salud() -> dict:
    return {"estado": "ok"}

@app.get("/ventas/por-producto", response_model=list[TotalPorProducto])
def ventas_por_producto() -> list[TotalPorProducto]:
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(SQL_TOTAL_POR_PRODUCTO)
            filas = cursor.fetchall()

    return [
        TotalPorProducto(producto=producto, total=float(total))
        for producto, total in filas
    ]


@app.get("/ventas/por-categoria", response_model=list[TotalPorCategoria])
def ventas_por_categoria() -> list[TotalPorCategoria]:
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(SQL_TOTAL_POR_CATEGORIA)
            filas = cursor.fetchall()

    return [
        TotalPorCategoria(categoria=categoria, total=float(total))
        for categoria, total in filas
    ]