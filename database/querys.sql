-- QUERYS

-- 1. Obtener productos activos

SELECT	p.codigo, p.nombre AS producto, p.stock, c.nombre AS categoria
FROM	producto p LEFT JOIN categoria c
			on p.id_categoria = c.id_categoria
WHERE	p.activo = 1
GROUP BY	p.codigo, p.nombre, p.stock, c.nombre
		
-- 2. Obtener total de productos activos por categoría

SELECT	c.nombre, COUNT(p.id_producto) AS Cantidad_Activos
FROM	categoria c LEFT JOIN producto p
			on p.id_categoria = c.id_categoria
			AND	p.activo = 1 
GROUP BY	c.id_categoria, c.nombre
ORDER BY	Cantidad_Activos DESC

-- 3. Desactivar un producto

UPDATE	producto
SET		activo = 0
WHERE	id_producto = 2