import pandas as pd

from limpieza import limpiar_ventas
from db import obtener_conexion

INSERT_VENTA = """
    INSERT INTO ventas (fecha, producto, categoria, cantidad, precio_unitario)
    VALUES (%s, %s, %s, %s, %s)
"""


def preparar_filas(df: pd.DataFrame) -> list[tuple]:
    filas = []
    for fila in df.itertuples():
        filas.append((
            fila.fecha,
            fila.producto,
            fila.categoria,
            int(fila.cantidad),
            float(fila.precio_unitario),
        ))
    return filas


def main() -> None:
    df = pd.read_csv("ventas_sucias.csv")
    limpio = limpiar_ventas(df)
    filas = preparar_filas(limpio)

    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.executemany(INSERT_VENTA, filas)
    print(f"Se insertaron {len(filas)} filas")


if __name__ == "__main__":
    main()