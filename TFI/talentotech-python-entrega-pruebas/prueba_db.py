import sqlite3
import os
os.chdir(os.path.dirname(__file__))

def ejecutar_query(dbname:str, query:str):
	try:
		conexion = sqlite3.connect(dbname)
		cursor = conexion.cursor()
		cursor.execute(query)
		conexion.commit()
		conexion.close()
	except:
		print('No se pudo establecer conexión con la base')
  
def agregar_producto(dbname, tablename):
	producto = 'reel'
	categoria = 'pesca'
	precio = 15000
	query = f'INSERT INTO {tablename} (producto, categoria, precio) VALUES ("{producto}", "{categoria}", "{precio}")'
	ejecutar_query(dbname, query)
def main():
	agregar_producto('data.db', 'productos')

if __name__ == '__main__':
	main()