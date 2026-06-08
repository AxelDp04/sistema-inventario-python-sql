-- =============================================================
-- PASO 1: CREACIÓN DE LA BASE DE DATOS
-- =============================================================

CREATE DATABASE SistemaInventarioReal;
GO -- GO le dice a SQL que termine esta acción antes de pasar a la siguiente.


-- =============================================================
-- PASO 2: SELECCIONAR LA BASE DE DATOS
-- =============================================================

-- USE le ordena a SQL Server que todas las tablas que creemos a partir
-- de ahora se guarden estrictamente dentro de este contenedor recién hecho.
USE SistemaInventarioReal;
GO


-- =============================================================
-- PASO 3: CREACIÓN DE LA TABLA DE PRODUCTOS (TU STOCK REAL)
-- =============================================================

-- CREATE TABLE diseña la estructura de la cuadrícula (filas y columnas)
-- donde se almacenará cada artículo de la tienda de forma permanente.
CREATE TABLE Productos (

    -- Id: Es el código de barra o cédula única del producto.
    -- INT: Significa que solo acepta números enteros (1, 2, 3...).
    -- IDENTITY(1,1): Hace que SQL Server sume el código solo. El primer producto será 1, el segundo 2, etc.
    -- PRIMARY KEY: Garantiza que este número jamás se repita, evitando confusiones en el inventario.
    Id INT IDENTITY(1,1) PRIMARY KEY,

    -- Nombre: Espacio para guardar el texto identificador del artículo (ej. 'Zapato').
    -- VARCHAR(100): Tipo de dato para texto variable con un límite máximo de 100 caracteres.
    -- NOT NULL: Obliga al sistema a ingresar un nombre. No permite dejar el campo vacío.
    Nombre VARCHAR(100) NOT NULL,

    -- Precio: Guarda el valor monetario del producto.
    -- DECIMAL(10,2): Guarda números exactos. Reserva 10 dígitos en total y 2 obligatorios para centavos (ej: 99.99).
    -- NOT NULL: No permite registrar un producto gratis por descuido o error.
    Precio DECIMAL(10,2) NOT NULL,

    -- Stock: Cantidad física real disponible en tu almacén o tramería.
    -- INT: Solo números enteros (no puedes vender media camisa).
    -- NOT NULL: Exige ingresar cuántos artículos existen desde el primer instante.
    Stock INT NOT NULL
);
GO
