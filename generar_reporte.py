import pandas as pd
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font, PatternFill

from reportes import leer_ventas_db

ARCHIVO_SALIDA = "reporte_ventas.xlsx"
FORMATO_MONEDA = '"$"#,##0.00'


def construir_resumen(df: pd.DataFrame, columna: str) -> pd.DataFrame:
    resumen = df.groupby(columna)["total"].sum().sort_values(ascending=False)
    return resumen.reset_index()


def formatear_hoja_resumen(hoja, titulo_grafico: str) -> None:
    for celda in hoja[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor="1F4E78")

    hoja.column_dimensions["A"].width = 22
    hoja.column_dimensions["B"].width = 16

    for fila in hoja.iter_rows(min_row=2, min_col=2, max_col=2):
        for celda in fila:
            celda.number_format = FORMATO_MONEDA

    grafico = BarChart()
    grafico.title = titulo_grafico
    grafico.x_axis.delete = False
    grafico.y_axis.delete = False
    datos = Reference(hoja, min_col=2, min_row=1, max_row=hoja.max_row)
    categorias = Reference(hoja, min_col=1, min_row=2, max_row=hoja.max_row)
    grafico.add_data(datos, titles_from_data=True)
    grafico.set_categories(categorias)
    hoja.add_chart(grafico, "D2")


def main() -> None:
    df = leer_ventas_db()
    df["total"] = df["cantidad"] * df["precio_unitario"]

    por_producto = construir_resumen(df, "producto")
    por_categoria = construir_resumen(df, "categoria")

    with pd.ExcelWriter(ARCHIVO_SALIDA, engine="openpyxl") as escritor:
        por_producto.to_excel(escritor, sheet_name="Por producto", index=False)
        por_categoria.to_excel(escritor, sheet_name="Por categoría", index=False)
        df.to_excel(escritor, sheet_name="Detalle", index=False)

        formatear_hoja_resumen(escritor.sheets["Por producto"], "Ventas por producto")
        formatear_hoja_resumen(escritor.sheets["Por categoría"], "Ventas por categoría")

    print(f"Reporte generado: {ARCHIVO_SALIDA}")


if __name__ == "__main__":
    main()