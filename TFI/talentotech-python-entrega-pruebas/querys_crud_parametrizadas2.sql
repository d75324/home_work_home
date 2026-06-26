/* EJEMPLO DE INSERT */
-- INSERT INTO productos (nombre, descripcion, categoria, cantidad, precio) VALUES ('reel','pesca', 'pesca', 5, 150);
-- INSERT INTO productos (nombre, descripcion, categoria, cantidad, precio) VALUES ('short','costos', 'fulbo', 20, 270);
-- INSERT INTO productos (nombre, descripcion, categoria, cantidad, precio) VALUES ('asdf','descasdfa', 'fghj', 30, 570);

/* EJEMPLO DE SELECT */

-- Vamos a tener que usar los "?" si queremos hacer un WHERE.
-- cursor.execute('SELECT * FROM productos WHERE producto == ?', ("Lápiz",))
-- SELECT * FROM productos;
-- SELECT descripcion FROM productos WHERE id=5;
-- SELECT * FROM productos;

/* EJEMPLO DE UPDATE */
-- cursor.execute('UPDATE productos SET nombre = ?, cantidad = ?, precio = ? WHERE id == ?;', ('papa', 6, 25.50, 1));
-- UPDATE productos SET nombre = 'peras', cantidad = 5, precio = 327 WHERE id == 6;
-- UPDATE productos SET nombre = 'zuelo', cantidad = 7, precio = 7.51 WHERE id == 5;

/* EJEMPLO DE DELETE */
-- cursor.execute(DELETE FROM productos WHERE nombre == ?;', ('papa', ));
-- DELETE FROM productos WHERE nombre == 'asdf';
