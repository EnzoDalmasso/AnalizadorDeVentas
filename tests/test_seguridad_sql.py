import pytest

from seguridad_sql import validar_sql


def test_acepta_select_simple():
    resultado = validar_sql("SELECT * FROM ventas")
    assert resultado.upper().startswith("SELECT")


def test_agrega_limit_si_no_tiene():
    resultado = validar_sql("SELECT * FROM ventas")
    assert "LIMIT" in resultado.upper()


def test_respeta_limit_existente():
    resultado = validar_sql("SELECT * FROM ventas LIMIT 5")
    assert resultado.upper().count("LIMIT") == 1


def test_rechaza_delete():
    with pytest.raises(ValueError):
        validar_sql("DELETE FROM ventas")


def test_rechaza_drop():
    with pytest.raises(ValueError):
        validar_sql("DROP TABLE ventas")


def test_rechaza_multiples_sentencias():
    with pytest.raises(ValueError):
        validar_sql("SELECT 1; DROP TABLE ventas")
        

def test_rechaza_select_for_update():
    with pytest.raises(ValueError):
        validar_sql("SELECT * FROM ventas FOR UPDATE")


def test_rechaza_select_into():
    with pytest.raises(ValueError):
        validar_sql("SELECT * INTO copia FROM ventas")


def test_acepta_columna_con_palabra_parecida():
    resultado = validar_sql("SELECT updated_at FROM ventas")
    assert resultado.upper().startswith("SELECT")