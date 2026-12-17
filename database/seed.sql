-- SET DE DATOS INICIAL

INSERT INTO categoria (nombre) 
VALUES	('Tecnología'), 
		('Ferretería'), 
		('Cocina'), 
		('Ropa'),
		('Librería')

INSERT INTO producto (codigo, id_categoria, nombre, stock, activo)
VALUES	(1000, 1, 'Teclado', 10, 1),
		(1001, 1, 'Mouse', 15, 1),
		(1002, 1, 'Monitor', 4, 1),
		(1003, 1, 'Micrófono', 0, 0),
		(2000, 2, 'Martillo', 6, 1),
		(2001, 2, 'Metro', 8, 1),
		(2002, 2, 'Desarmador plano', 0, 0),
		(2003, 2, 'Desarmador cruz', 0, 1),
		(3000, 3, 'Sartén', 7, 1),
		(3001, 3, 'Cuchara', 30, 1),
		(3002, 3, 'Tenedor', 23, 1),
		(3003, 3, 'Cuchillo', 2, 1),
		(4000, 4, 'Playera', 0, 0),
		(4001, 4, 'Pantalón', 8, 1),
		(4002, 4, 'Calcetín', 10, 1),
		(4003, 4, 'Gorra', 0, 0)