import sqlite3
import os

os.chdir(os.path.dirname(__file__))

# CREATE TABLE "bondi" (
# 	"id"	INTEGER NOT NULL,
# 	"nombre"	TEXT NOT NULL,
# 	"precio"	INTEGER NOT NULL CHECK(precio >0),
# 	PRIMARY KEY("id" AUTOINCREMENT)
# );

def ejecutar_query(dbname:str , query):
    try: 
        conexion = sqlite3.connect("colonia5.db")
        cursor = conexion.cursor()
        #nombre = input('Ingrese el nombre del producto: ')
        #precio = input('Ingrese el precio: ')
        cursor.execute(query)
        conexion.commit()
        conexion.close()
    except:
        print('Unable to connect to database')

def agregar(dbname):
    nombre = 'felipao' #input('Ingrese nombre: ')
    precio = 728 #input('Ingrese el precio: ')
    query = f'INSERT INTO productos (nombre, precio) VALUES ({nombre}, {precio})'
    ejecutar_query(dbname, query)

def main():
    agregar('colonia8.db', 'productos')

if __name__ == 'main':
    main()



    