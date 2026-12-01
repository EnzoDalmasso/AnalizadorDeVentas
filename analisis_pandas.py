import pandas as pd


def main() -> None:
    df = pd.read_csv("ventas.csv", parse_dates=["fecha"])
    print(df.dtypes)
    df["total"] = df["cantidad"] * df["precio_unitario"]

    por_producto = df.groupby("producto")["total"].sum()
    por_producto = por_producto.sort_values(ascending=False)
    print("Por producto:")
    print(por_producto)

    por_categoria = df.groupby("categoria")["total"].sum()
    por_categoria = por_categoria.sort_values(ascending=False)
    print("\nPor categoría:")
    print(por_categoria)

    por_dia = df.groupby("fecha")["total"].sum()
    print("\nPor día:")
    print(por_dia)

    bebidas = df[df["categoria"] == "Bebidas"]
    print("\nSolo bebidas:")
    print(bebidas)

    desde_el_3 = df[df["fecha"] >= "2026-11-03"]
    print("\nDesde el 3 de noviembre:")
    print(desde_el_3)

    total = df["total"].sum()

    desde_el_3_total = desde_el_3["total"].sum()
    print(f"\nTotal de ventas: ${desde_el_3_total:.2f}")

if __name__ == "__main__":
    main()