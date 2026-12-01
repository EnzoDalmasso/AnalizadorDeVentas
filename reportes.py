import pandas as pd

from db import obtener_conexion

SQL_VENTAS = """
    SELECT fecha, producto, categoria, cantidad, precio_unitario
    FROM ventas
"""

SQL_TOTAL_POR_PRODUCTO = """
    SELECT producto, SUM(cantidad * precio_unitario) AS total
    FROM ventas
    GROUP BY producto
    ORDER BY total DESC
"""

SQL_TOTAL_POR_CATEGORIA = """
    SELECT categoria, SUM(cantidad * precio_unitario) AS total
    FROM ventas
    GROUP BY categoria
    ORDER BY total DESC
"""


def leer_ventas_db() -> pd.DataFrame:
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(SQL_VENTAS)
            columnas = [col.name for col in cursor.description]
            filas = cursor.fetchall()
    df = pd.DataFrame(filas, columns=columnas)
    df["precio_unitario"] = df["precio_unitario"].astype(float)
    df["fecha"] = pd.to_datetime(df["fecha"])
    return df


def ejecutar_consulta(sql: str) -> list[tuple]:
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(sql)
            return cursor.fetchall()


def main() -> None:
    print("Total por producto (SQL):")
    for producto, total in ejecutar_consulta(SQL_TOTAL_POR_PRODUCTO):
        print(f"  {producto}: ${total:.2f}")

    print("\nTotal por categoría (SQL):")
    for categoria, total in ejecutar_consulta(SQL_TOTAL_POR_CATEGORIA):
        print(f"  {categoria}: ${total:.2f}")


if __name__ == "__main__":
    main()