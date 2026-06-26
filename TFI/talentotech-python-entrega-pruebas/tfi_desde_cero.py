import sqlite3
import os

os.chdir(os.path.dirname(__file__))

archivo_db_nombre = 'inventario_0.db'
tabla_nombre = 'productos'
campos = ('nombre', 'descripcion', 'cantidad', 'precio', 'categoria')
# pk = campos[0]
# campos_sin_pk = campos[1::]
create_table_sql = f'''
CREATE TABLE IF NOT EXISTS "{tabla_nombre}" (
	"id"	INTEGER NOT NULL UNIQUE,
	"nombre"	TEXT NOT NULL CHECK((trim("nombre") <> '' AND trim("nombre") GLOB '[A-Za-z0-9]*') AND length("nombre") <= 30),
	"descripcion"	TEXT,
	"cantidad"	INTEGER NOT NULL CHECK(("cantidad" >= 0)),
	"precio"	REAL NOT NULL CHECK(("precio" >= 0)),
	"categoria"	TEXT,
	PRIMARY KEY("id" AUTOINCREMENT)
) STRICT;'''

try:
    conexion = sqlite3.connect(archivo_db_nombre)
    cursor = conexion.cursor()
    cursor.execute(create_table_sql)
    conexion.commit()
    conexion.close()
except:
    print('No pude conectarme a la base.')


# Insertar Registro:
# query con marcas de interpolación "?" para execute.
query_insert = f'INSERT INTO {tabla_nombre} {repr(campos)} VALUES (?, ?, ?, ?, ?);' 
# # Pido valores al usuario:
nombre = input('Ingrese nombre del producto: ')
descripcion = input('Ingrese descripción: ')
cantidad = int(input('Ingrese cantidad del producto: '))
precio = float(input('Ingrese el precio del producto: '))
categoria = input('Ingrese categoría: ')
valores = nombre, descripcion, cantidad, precio, categoria # tupla con los valores a insertar en el orden necesario.

try:
    conexion = sqlite3.connect(archivo_db_nombre)
    cursor = conexion.cursor()
    cursor.execute(query_insert, valores)
    conexion.commit()
    conexion.close()
except:
    print('No pude conectarme a la base.')
