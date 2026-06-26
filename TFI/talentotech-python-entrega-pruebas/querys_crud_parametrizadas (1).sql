/* EJEMPLO DE INSERT */
 
-- cursor.execute('INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)', ("Lápiz", 4, 25.50));

/* EJEMPLO DE SELECT */

-- Vamos a tener que usar los "?" si queremos hacer un WHERE.
-- cursor.execute('SELECT * FROM productos WHERE producto == ?', ("Lápiz",))

/* EJEMPLO DE UPDATE */
-- cursor.execute('UPDATE productos SET nombre = ?, cantidad = ?, precio = ? WHERE id == ?;', ('papa', 6, 25.50, 1));

/* EJEMPLO DE DELETE */
-- cursor.execute(DELETE FROM productos WHERE nombre == ?;', ('papa', ));
