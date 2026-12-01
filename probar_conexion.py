import os

import psycopg
from dotenv import load_dotenv

load_dotenv()


def main() -> None:
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    ) as conexion:
        with conexion.cursor() as cursor:
            cursor.execute("SELECT version();")
            print(cursor.fetchone()[0])
            cursor.execute("SELECT COUNT(*) FROM ventas;")
            print("Filas en ventas:", cursor.fetchone()[0])


if __name__ == "__main__":
    main()
    