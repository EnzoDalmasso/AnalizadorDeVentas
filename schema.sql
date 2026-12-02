CREATE TABLE ventas (
    id SERIAL PRIMARY KEY,
    fecha DATE NOT NULL,
    producto VARCHAR(100) NOT NULL,
    categoria VARCHAR(50) NOT NULL,
    cantidad INTEGER NOT NULL CHECK (cantidad > 0),
    precio_unitario NUMERIC(12,2) NOT NULL CHECK (precio_unitario >= 0)
);

CREATE ROLE ventas_lectura LOGIN PASSWORD 'CAMBIAR_CLAVE';
GRANT CONNECT ON DATABASE ventas_db TO ventas_lectura;
GRANT USAGE ON SCHEMA public TO ventas_lectura;
GRANT SELECT ON ventas TO ventas_lectura;