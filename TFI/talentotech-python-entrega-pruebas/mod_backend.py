import sqlite3
import mod_frontend as fe

# Variables Globales para todas las funciones del módulo mod_backend #
numeral = 0
productos = []
encabezado = ['numeral','nombre', 'categoría', 'precio']

archivo_db_nombre = 'inventario_004.db'
tabla_nombre = 'productos'
campos = ('nombre', 'descripcion', 'cantidad', 'precio', 'categoria')

# inicializo la tabla, provisoriamente inventario_001
def inicializa_db():
    # archivo_db_nombre = 'inventario_003.db'
    # tabla_nombre = 'productos'
    # campos = ('nombre', 'descripcion', 'cantidad', 'precio', 'categoria')
    pk = campos[0] # solo el campo de ID
    campos_sin_pk = campos[1::] # todos los campos menos el campo ID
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

def agregar_producto():
    # Insertar Registro:
    # query con marcas de interpolación "?" para execute.
    query_insert = f'INSERT INTO {tabla_nombre} {repr(campos)} VALUES (?, ?, ?, ?, ?);' 
    # # Pido valores al usuario:
    nombre = input('Ingrese nombre del producto: ')
    descripcion = input('Ingrese descripción: ')
    cantidad = fe.valida_entero()
    precio = float(input('Ingrese el precio del producto: '))
    categoria = input('Ingrese categoría: ')
    valores = nombre, descripcion, cantidad, precio, categoria # tupla con los valores a insertar en el orden necesario.
    print(valores)
    try:
        conexion = sqlite3.connect(archivo_db_nombre)
        cursor = conexion.cursor()
        cursor.execute(query_insert, valores)
        conexion.commit()
        conexion.close()
    except:
        print('No pude conectarme a la base.')

# no estoy usando ejectuar_query
def ejecutar_query(archivo_db_nombre, query):
	try:
		conexion = sqlite3.connect(archivo_db_nombre)
		cursor = conexion.cursor()
		cursor.execute(query)
		conexion.commit()
		conexion.close()
	except:
		print('no se pudo conectar a la base')

def mostrar_productos():
    query = f'SELECT * FROM {tabla_nombre};'
    try:
        conexion = sqlite3.connect(archivo_db_nombre)
        cursor = conexion.cursor()
        cursor.execute(query)
        resultados = cursor.fetchall()
        # si la tabla está vacía tengo que avisar
        if not resultados:
            print()
            print("\nLa base de datos está vacía. No hay productos para mostrar.")
            return False        
        # Definimos los encabezados de la tabla
        encabezados = ["ID", "Nombre", "Descripción", "Cantidad", "Precio", "Categoría"]

        # encabezados alineados
        print(f"{encabezados[0]:<5} | {encabezados[1]:<12} | {encabezados[2]:<15} | {encabezados[3]:>8} | {encabezados[4]:>10} | {encabezados[5]:>12}")
        print("~" * 77) # Línea separadora

        # recorro las filas de la base de datos
        for fila in resultados:
            # desempaqueto la tupla
            id_prod, nombre, descripcion, cantidad, precio, categoria = fila
            
            # imprimo los datos
            print(f"{id_prod:<5} | {nombre:<12} | {descripcion:<15} | {cantidad:>8} | ${precio:>9.2f} | {categoria:>12}")
        print("~" * 77)
        
        
        
    except:
        print('No pude conectarme a la base.')

def buscar_producto():
    """
    Busca un producto cargado en la Base
    """
    # Búsqueda de productos: El sistema debe permitir buscar productos por su nombre. 
    # Si encuentra coincidencias, debe mostrar la información completa de los productos 
    # que coincidan. Si no hay coincidencias, debe informar que no se encontraron resultados.
    buscar = input('Ingrese el nombre del producto a buscar: ')
    encontrado = False # bandera
    print()
    for campo in encabezado:
        print(f'{campo:<15}', end='')
    print()
    print('~'*58)
    for producto in productos:
        if buscar == producto[1]:
            for item in producto:
                print(f'{item:<15}', end='')
            print()
            encontrado = True
    if not encontrado:
        print(f'El producto con nombre {buscar} no existe...')
    #input("\nPresione Enter para volver al menú...")

def eliminar_producto():
    """
    Elimina un producto de la base
    """
    eliminar = int(input('Ingrese ID del producto a eliminar: '))
    query_delete = f'DELETE FROM {tabla_nombre} WHERE id == ?;' # ID == eliminar

    try:
        conexion = sqlite3.connect(archivo_db_nombre)
        cursor = conexion.cursor()
        cursor.execute(query_delete)
        conexion.commit()
        conexion.close()
        print(f'SE ELIMINO EL Producto con ID -> {eliminar}')
    except:
        print('No pude conectarme a la base\n') 
    
    # eliminar = int(input('Ingrese el numeral del producto a eliminar: '))

    # encontrado = False
    # for producto in productos:
    #     if producto[0] == eliminar:
    #         print(f'Se ha eliminado ** {producto[1]} ** de la lista')
    #         productos.remove(producto)
    #         encontrado = True
    #         break

    # if encontrado: # voy a re-indexar 'productos' para se muestren ordenados cuando ejecuto opción 2
    #     for i in range (len(productos)):
    #         productos[i][0] = i + 1
    # else: # si el valor para 'eliminado' no se encuentra.
    #     print ('Ingrese un numeral válido')
    # input("\nPresione Enter para volver al menú...")

# OPCIÓN 2
# puedo traer toda la tabla e iterarla a partir del pk...
# cuando encuentro el campo que quiero modificar, ejecuto la función
# la función devuelve nuevos valores
# actualizo la tabla.

def actualizar_registro(): # working on...
    registro_a_modificar = int(input('Ingrese el ID del registro a modificar: '))
    # Conectarme a la tabla y traer ese campo:
    pk = campos[0] # solo el campo de ID
    campos_sin_pk = campos[1::] # todos los campos menos el campo ID
    query = f'SELECT * FROM {tabla_nombre} WHERE id == registro_a_modificar;'
    try:
        
        conexion = sqlite3.connect(archivo_db_nombre)
        cursor = conexion.cursor()
        cursor.execute(query)
        resultados = cursor.fetchall()
        campos_sin_pk = resultados[1::]
        campos_sin_pk = ["nombre", "descripcion", "cantidad", "precio", "categoria"]
        print(campos_sin_pk)
        updated_campo_sin_pk = []
        for dato in campos_sin_pk:
            dato = input('Ingrese el nuevo valor o ENTER para continuar sin cambios: ')
            if dato != '':
                updated_campo_sin_pk.append(dato)
        print(updated_campo_sin_pk)
        print(campos_sin_pk)
    except:
        print()
    ...