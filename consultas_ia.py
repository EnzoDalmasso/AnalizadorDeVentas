import re

import ollama

MODELO = "qwen2.5-coder:7b"

ESQUEMA = """Base de datos PostgreSQL con una sola tabla:

ventas (
    id integer,
    fecha date,
    producto varchar,
    categoria varchar,
    cantidad integer,
    precio_unitario numeric
)

El total de una venta es cantidad * precio_unitario.
Valores de categoria: 'Almacen', 'Bebidas'."""

INSTRUCCIONES = (
    "Sos un asistente que traduce preguntas en español a SQL de PostgreSQL. "
    "Respondé únicamente con una consulta SELECT, sin explicaciones ni markdown. "
    "Usá solo la tabla y las columnas del esquema. "
    "Cuando pregunten por totales, facturación o 'el que más', usá SUM y GROUP BY. "
    "Para filtrar por nombre de producto usá ILIKE con comodines, por ejemplo producto ILIKE '%fideos%'.\n\n"
    + ESQUEMA
)


def generar_sql(pregunta: str) -> str:
    respuesta = ollama.chat(
        model=MODELO,
        messages=[
            {"role": "system", "content": INSTRUCCIONES},
            {"role": "user", "content": pregunta},
        ],
        options={"temperature": 0},
    )
    return respuesta["message"]["content"]

def limpiar_respuesta_sql(texto: str) -> str:
    bloque = re.search(r"```(?:sql)?\s*(.*?)```", texto, re.DOTALL)
    if bloque:
        return bloque.group(1).strip()
    return texto.strip()

if __name__ == "__main__":
    print(generar_sql("Cuando pregunten por totales, facturación o 'el que más', usá SUM y GROUP BY."))