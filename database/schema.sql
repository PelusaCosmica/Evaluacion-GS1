-- Crear base de datos
CREATE DATABASE AlmacenGS1
GO

USE AlmacenGS1
GO

-- ** Definición de tablas y restricciones **
CREATE TABLE categoria(
	id_categoria INT IDENTITY(1,1) NOT NULL, -- llave primaria
	nombre VARCHAR(50) NOT NULL,			 -- nombre de la categoría (no puede ser null

	CONSTRAINT PK_categoria PRIMARY KEY (id_categoria))
GO

CREATE TABLE producto(
	id_producto INT IDENTITY(1,1) NOT NULL, -- llave primaria
	id_categoria INT NOT NULL,				-- llave foránea
	codigo INT NOT NULL,					-- código unico de producto
	nombre VARCHAR (50) NOT NULL,			-- nombre de producto
	stock INT NOT NULL DEFAULT 0,			-- cantidad de productos disponibles (no puede ser negativa)
	activo BIT NOT NULL DEFAULT 1,			-- estado del producto

	CONSTRAINT PK_producto PRIMARY KEY (id_producto),
	CONSTRAINT UQ_producto_codigo UNIQUE (codigo),
	CONSTRAINT CK_producto_stock CHECK (stock >= 0),
	CONSTRAINT FK_categoria FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria))
GO