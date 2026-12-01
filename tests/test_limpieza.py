import pandas as pd

from limpieza import limpiar_ventas


def armar_df(filas: list[tuple]) -> pd.DataFrame:
    return pd.DataFrame(
        filas,
        columns=["fecha", "producto", "categoria", "cantidad", "precio_unitario"],
    )


def test_normaliza_nombres_de_producto():
    df = armar_df([
        ("2026-11-01", "  YERBA 1KG ", "Almacen", 1.0, 4500.0),
        ("2026-11-01", "yerba 1kg", "Almacen", 2.0, 4500.0),
    ])

    resultado = limpiar_ventas(df)

    assert set(resultado["producto"]) == {"Yerba 1kg"}


def test_descarta_filas_con_cantidad_vacia():
    df = armar_df([
        ("2026-11-01", "Yerba 1kg", "Almacen", 3.0, 4500.0),
        ("2026-11-02", "Fideos 500g", "Almacen", None, 1900.0),
    ])

    resultado = limpiar_ventas(df)

    assert len(resultado) == 1
    assert resultado.iloc[0]["producto"] == "Yerba 1kg"

def test_elimina_filas_duplicadas():
    df = armar_df([
        ("2026-11-03", "Cerveza 1L", "Bebidas", 8.0, 3200.0),
        ("2026-11-03", "Cerveza 1L", "Bebidas", 8.0, 3200.0),
        ("2026-11-04", "Yerba 1kg", "Almacen", 1.0, 4500.0),
    ])

    resultado = limpiar_ventas(df)

    assert len(resultado) == 2

def test_descarta_filas_con_cantidad_negativa():
    df = armar_df([
        ("2026-11-01", "Yerba 1kg", "Almacen", 3.0, 4500.0),
        ("2026-11-02", "Fideos 500g", "Almacen", -1.0, 1900.0),
    ])

    resultado = limpiar_ventas(df)

    assert len(resultado) == 1
    assert resultado.iloc[0]["producto"] == "Yerba 1kg"