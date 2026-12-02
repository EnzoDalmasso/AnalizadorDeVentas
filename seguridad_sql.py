import re

PALABRAS_PROHIBIDAS = ["INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "TRUNCATE", "CREATE", "GRANT", "INTO"]


def validar_sql(sql: str, limite: int = 100) -> str:
    """Devuelve el SQL listo para ejecutar o lanza ValueError si no es seguro."""
    sql = sql.strip().rstrip(";")

    if ";" in sql:
        raise ValueError("No se permiten varias sentencias")

    if not sql.upper().startswith("SELECT"):
        raise ValueError("Solo se permiten consultas SELECT")

    for palabra in PALABRAS_PROHIBIDAS:
        if re.search(rf"\b{palabra}\b", sql.upper()):
            raise ValueError(f"Palabra no permitida: {palabra}")

    if "LIMIT" not in sql.upper():
        sql = f"{sql} LIMIT {limite}"

    return sql