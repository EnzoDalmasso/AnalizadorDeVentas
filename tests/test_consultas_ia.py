from consultas_ia import limpiar_respuesta_sql


def test_quita_bloque_markdown():
    texto = "```sql\nSELECT 1\n```"
    assert limpiar_respuesta_sql(texto) == "SELECT 1"


def test_deja_sql_sin_markdown():
    assert limpiar_respuesta_sql("  SELECT 1  ") == "SELECT 1"


def test_ignora_explicacion_fuera_del_bloque():
    texto = "Acá tenés:\n```sql\nSELECT 1\n```\nEspero que sirva"
    assert limpiar_respuesta_sql(texto) == "SELECT 1"