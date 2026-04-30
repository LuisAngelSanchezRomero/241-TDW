-- Crear la base de datos
CREATE DATABASE RetoCRUD;

-- Usar la base de datos
USE RetoCRUD;

-- Crear la tabla items
CREATE TABLE items (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(255) NOT NULL
);

-- Insertar datos
INSERT INTO items (name) VALUES 
('Teclado Magnetico'),
('Mouse xblade RGB'),
('Impresora EPSON L3110');

-- Consultar todos los items
SELECT * FROM items;