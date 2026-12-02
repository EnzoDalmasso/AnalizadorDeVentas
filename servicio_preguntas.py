from decimal import Decimal

from consultas_ia import generar_sql, limpiar_respuesta_sql
from db import obtener_conexion_lectura
from seguridad_sql import validar_sql


def convertir_valor(valor):
    if isinstance(valor, Decimal):
        return float(valor)
    return valor


def responder_pregunta(pregunta: str) -> dict:
    sql_del_modelo = limpiar_respuesta_sql(generar_sql(pregunta))
    sql = validar_sql(sql_del_modelo)

    with obtener_conexion_lectura() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(sql)
            columnas = [columna.name for columna in cursor.description]
            filas = cursor.fetchall()

    return {
        "sql": sql,
        "columnas": columnas,
        "filas": [[convertir_valor(valor) for valor in fila] for fila in filas],
    }

if __name__ == "__main__":
    resultado = responder_pregunta("¿Cuánto se vendió en total por categoría?")
    print(resultado["sql"])
    print(resultado["columnas"])
    for fila in resultado["filas"]:
        print(fila)