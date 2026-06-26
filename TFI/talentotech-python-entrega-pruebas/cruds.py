import sqlite3
import os
os.chdir(os.path.dirname(__file__))

# Variables generales:
archivo_base_nombre = 'data.db'
tabla_nombre = 'productos'
campos = ('nombre', 'cantidad', 'precio')
tabla_definicion = f'''
CREATE TABLE IF NOT EXISTS "{tabla_nombre}" (
    "id"	INTEGER NOT NULL,
    "nombre"	TEXT NOT NULL,
	"cantidad"	INTEGER NOT NULL,
	"precio"	REAL NOT NULL CHECK("precio" >= 0),
	PRIMARY KEY("id" AUTOINCREMENT)
);
'''
# Crear tabla si no existe, este es un proceso que tiene que ejecutarse una sola vez
# en cada inicio de nuestro programa.

try:
    conexion = sqlite3.connect(archivo_base_nombre)
    cursor = conexion.cursor()
    # query para crear la tabla si no existe:
    cursor.execute(tabla_definicion)
    conexion.commit()
    conexion.close()
except:
    print('No pude conectarme a la base.')

# Insertar Registro:
query_insert = f'INSERT INTO {tabla_nombre} {repr(campos)} VALUES (?, ?, ?);' # query con marcas de interpolación "?" para execute.
# Pido valores al usuario:
nombre = input('Ingrese nombre del producto: ')
cantidad = int(input('Ingrese cantidad del producto: '))
precio = float(input('Ingrese el precio del producto: '))

valores = nombre, cantidad, precio # tupla con los valores a insertar en el orden necesario.

# try:
#     conexion = sqlite3.connect(archivo_base_nombre)
#     cursor = conexion.cursor()
#     cursor.execute(query_insert, valores)
#     conexion.commit()
#     conexion.close()
# except:
#     print('No pude conectarme a la base.')
    
# Ver todos los registros: # ver métodos fetchone y fetchall
query_select = f'SELECT * FROM {tabla_nombre};'
try:
    conexion = sqlite3.connect(archivo_base_nombre)
    cursor = conexion.cursor()
    # query para crear la tabla si no existe:
    cursor.execute(query_select)
    resultados = cursor.fetchall()
    print(resultados)
    conexion.close()
except:
    print('No pude conectarme a la base.')

# Modificar un registro:
# qué necesito?
# - el id del producto a modificar, eso me lo da el usuario.
# - 2 estrategias, 1) pedir al usuario el campo o campos a modificar, 
# 2da) recorrer todos los campos y que el usuario ingrese solo enter para los que no quiere modificar, y el nuevo valor en los que sí.
# con eso construimos una tupla con todos los valores y luego hacemos el update de todo, de los valores que se modificaron y de los que no.
# id_a_modificar = input('Ingrese el id del producto a modificar: ')

# query_update = 'UPDATE productos SET nombre = ?, cantidad = ?, precio = ? WHERE id == ?;'

# Borrar un registro:
