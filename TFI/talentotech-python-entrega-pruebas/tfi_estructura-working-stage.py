import os
import mod_backend as be
import mod_frontend as fe

def main():
    os.chdir(os.path.dirname(__file__))
    archivo_db_nombre = 'inventario_001.db'
    tabla_nombre = 'productos'
#     archivo_db_nombre = 'inventario.db'
#     tabla_nombre = 'productos'
#     campos = ('id', 'nombre', 'descripcion', 'cantidad', 'precio', 'categoria')
#     pk = campos[0]
#     campos_sin_pk = campos[1::]
    create_table_sql = f'''
# CREATE TABLE IF NOT EXISTS "{tabla_nombre}" (
# 	"id"	INTEGER NOT NULL UNIQUE,
# 	"nombre"	TEXT NOT NULL CHECK((trim("nombre") <> '' AND trim("nombre") GLOB '[A-Za-z0-9]*') AND length("nombre") <= 30),
# 	"descripcion"	TEXT,
# 	"cantidad"	INTEGER NOT NULL CHECK(("cantidad" >= 0)),
# 	"precio"	REAL NOT NULL CHECK(("precio" >= 0)),
# 	"categoria"	TEXT,
# 	PRIMARY KEY("id" AUTOINCREMENT)
# ) STRICT;'''
    
    be.inicializa_db(archivo_db_nombre, create_table_sql)
    while True: # Bucle principal
        fe.limpiar_consola()
        opcion = fe.menu()
        if opcion == '1': # Agrega
            ...
        elif opcion == '2': # Visualiza
            ...
        elif opcion == '3': # Actualiza
            ...
        elif opcion == '4': # Elimina
            ...
        elif opcion == '5': # Búsqueda
            ...
        elif opcion == '6': # Reporte
            ...
        elif opcion == '0': # Salir
            print('Gracias por utilizar el programa, saliendo...')
            fe.pausa() # Esta pausa es necesaria para la terminal de windows cuando hagamos un .exe de este código.
            break
        fe.pausa()
        
if __name__ == '__main__': # Punto de entrada de la aplicación
    main()