from db import obtener_conexion_lectura

with obtener_conexion_lectura() as conexion:
    with conexion.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM ventas")
        print(cursor.fetchone())

        try:
            cursor.execute("DELETE FROM ventas WHERE id = -1")
        except Exception as error:
            print("Bloqueado como esperábamos:", error)