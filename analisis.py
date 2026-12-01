import csv


def leer_ventas(ruta: str) -> list[dict]:
    ventas = []
    with open(ruta, newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            # acá convertís los valores de la fila
            fila["cantidad"] = int(fila["cantidad"])
            fila["precio_unitario"] = float(fila["precio_unitario"])
            ventas.append(fila)
    return ventas

def total_por_producto(ventas: list[dict]) -> dict[str, float]:
    totales: dict[str, float] = {}
    for venta in ventas:
        producto = venta["producto"]
        total_venta = venta["cantidad"] * venta["precio_unitario"]
        totales[producto] = totales.get(producto, 0) + total_venta
    return totales

def total_por_categoria(ventas: list[dict]) -> dict[str, float]:
    totales: dict[str, float] = {}
    for venta in ventas:
        categoria = venta["categoria"]
        total_venta = venta["cantidad"] * venta["precio_unitario"]
        totales[categoria] = totales.get(categoria, 0) + total_venta
    return totales

def main() -> None:
    ventas = leer_ventas("ventas.csv")
    print(ventas)
    totales = total_por_producto(ventas)
    ordenados = sorted(totales.items(), key=lambda x: x[1], reverse=True)
    for producto, total in ordenados:
        print(f"{producto}: ${total:.2f}")

    print("\nPor categoría:")
    totales_categoria = total_por_categoria(ventas)
    ordenados_categoria = sorted(totales_categoria.items(), key=lambda x: x[1], reverse=True)
    for categoria, total in ordenados_categoria:
        print(f"{categoria}: ${total:.2f}")


if __name__ == "__main__":
    main()