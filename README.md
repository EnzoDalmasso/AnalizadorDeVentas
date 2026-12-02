# Analizador de ventas

API en Python que limpia datos de ventas, los guarda en PostgreSQL, genera reportes en Excel y responde preguntas en lenguaje natural con un modelo de IA local, sin enviar datos a servicios externos.

## Qué hace

- Limpia un CSV de ventas con datos sucios (duplicados, nombres inconsistentes, cantidades vacías o negativas) usando pandas.
- Carga los datos limpios en PostgreSQL con consultas parametrizadas.
- Genera un reporte en Excel con totales por producto y por categoría, formato y gráfico.
- Expone una API con FastAPI: totales por producto, totales por categoría y un endpoint `/preguntar` que traduce una pregunta en español a SQL.

## Tecnologías

Python, pandas, PostgreSQL, psycopg 3, FastAPI, Pydantic, openpyxl, pytest y Ollama (modelo `qwen2.5-coder:7b`).

## Cómo responde preguntas de forma segura

El modelo escribe el SQL, pero el código nunca confía en lo que genera. Cada consulta pasa por cuatro capas:

1. **Limpieza:** se quita el markdown y el texto extra que agrega el modelo.
2. **Validación (`seguridad_sql.py`):** solo se aceptan consultas `SELECT`, de una única sentencia, sin palabras como `DELETE`, `DROP`, `UPDATE` o `INTO`, y con `LIMIT` automático.
3. **Usuario de solo lectura:** la consulta se ejecuta con un rol de PostgreSQL que solo tiene permiso de `SELECT`.
4. **Transparencia:** la respuesta incluye el SQL que se ejecutó, para poder revisarlo.

La respuesta del modelo puede ser incorrecta aunque el SQL sea válido, por eso conviene revisar siempre la consulta que devuelve la API.

## Estructura

```
analisis.py             Análisis inicial con csv
analisis_pandas.py      Análisis con pandas
limpieza.py             Limpieza de datos sucios
cargar_ventas.py        Carga a PostgreSQL
reportes.py             Consultas SQL de totales
generar_reporte.py      Reporte en Excel
db.py                   Conexiones (normal y de solo lectura)
consultas_ia.py         Prompt, llamada al modelo y limpieza de la respuesta
seguridad_sql.py        Validación del SQL generado
servicio_preguntas.py   Flujo completo de una pregunta
api.py                  API FastAPI
schema.sql              Tabla y usuario de solo lectura
tests/                  Tests con pytest
```

## Instalación

Requisitos: Python 3.12 o superior, PostgreSQL y [Ollama](https://ollama.com).

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull qwen2.5-coder:7b
```

1. Creá la base `ventas_db` en PostgreSQL y ejecutá `schema.sql` (cambiando `CAMBIAR_CLAVE` por una contraseña propia).
2. Copiá `.env.example` a `.env` y completá tus datos de conexión y las credenciales del usuario de solo lectura.
3. Cargá los datos de ejemplo: `python cargar_ventas.py`

## Uso

```powershell
uvicorn api:app --reload
```

La documentación interactiva queda en `http://127.0.0.1:8000/docs`.

| Método | Ruta | Descripción |
| --- | --- | --- |
| GET | `/salud` | Estado del servicio |
| GET | `/ventas/por-producto` | Total vendido por producto |
| GET | `/ventas/por-categoria` | Total vendido por categoría |
| POST | `/preguntar` | Pregunta en lenguaje natural |

Ejemplo de cuerpo para `/preguntar`:

```json
{"pregunta": "¿Cuánto se vendió en total por categoría?"}
```

## Tests

```powershell
pytest
```

## Próximos pasos

- Una lista de preguntas con respuesta conocida para evaluar la calidad del SQL generado.
- Pasar a los nombres reales de productos en el prompt.
- Segunda llamada al modelo para redactar la respuesta en español.