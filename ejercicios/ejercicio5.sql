--EJERCICIO 5: A partir de las siguientes tablas, generar una consulta SQL que identifique los libros que la alumna Sonia tiene prestados, que no ha
-- devuelto y cuyo préstamo está vencido al día 30/07/2021.

SELECT 
 l.id AS id_libro, l.nombre AS libro, 
 p.fecha_prestamo,
 (p.fecha_prestamo + (l.Dias_limite_prestamo || 'days')::interval) 
 AS fecha_vencimiento

FROM prestamo p
JOIN alumno a ON a.id = p.id_alumno
JOIN libro l ON l.id = p.id_libro
WHERE a.nombres = 'Sonia'
 AND p.Entregado = false
 AND (p.fecha_prestamo + (l.Dias_limite_prestamo || 'days')::interval) < DATE '2021-07-30';

-- se investigo la parte para poder calcular la fecha_vencimiento ya que dias_limite_prestamo no es una una cadena de tiempo
--RESULTADO DE LA CONSULTA SQL(simulada em postgreSQL)
| libro            | fecha_prestamo | fecha_vencimiento |
| ---------------- | -------------- | ----------------- |
| Redes neuronales | 05/04/2021     | 05/05/2021        |
| Desarrollo web   | 10/05/2021     | 20/05/2021        |
