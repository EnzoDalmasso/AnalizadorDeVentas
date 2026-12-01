import pandas as pd


def limpiar_ventas(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["producto"] = df["producto"].str.strip().str.capitalize()
    df = df.dropna(subset=["cantidad"])
    df = df.drop_duplicates()
    df = df[df["cantidad"] > 0]
    df["cantidad"] = df["cantidad"].astype(int)
    df["total"] = df["cantidad"] * df["precio_unitario"]
    return df


def main() -> None:
    df = pd.read_csv("ventas_sucias.csv")
    limpio = limpiar_ventas(df)
    print(limpio)
    print("Filas:", len(limpio))
    print("Total facturado:", limpio["total"].sum())


if __name__ == "__main__":
    main()