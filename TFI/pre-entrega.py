## Pre-Entrega ##
## Luis Vera Oliveros ##

import os, subprocess

item_existe = 0 # vale cero a menos que se haya ingresado un producto.
numeral = 0
nombre = 1
categoria = 2
precio = 3

productos = [] # lista de productos al principio y fuera de la opción 1 (agregar producto)
# La consigna es que el programa se pueda seguir usando hasta que el usuario salga.
# Si dejo productos = [] en el principio, cada vez que vuelva a entrar a la opción 1, la lista
# va a reiniciarse.

encabezado = ['numeral','nombre', 'categoría', 'precio']


while True:
    subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)
    #os.system('cls' if os.name == 'nt' else 'clear')

    print(
    '''
    Seleccione la opción deseada:
    1. Agregar producto
    2. Mostrar productos
    3. Buscar producto
    4. Eliminar producto
    0. Salir

    '''     
    )
    
    opcion = int(input('Ingrese una opción: '))
    if opcion == 1:
        cada_producto = []
        product_id = 0

        bandera = 1
        while bandera != 0:
            numeral += 1
            cada_producto.append(numeral)
            nombre = input('Ingrese el nombre del producto: ')
            if not nombre:
                print('Ingrese un nombre válido: ')
            else:
                cada_producto.append(nombre)
            categoria = input('Ingrese la categoría: ')
            if not categoria:
                print('Ingrese una categoría válida: ')
            else:
                cada_producto.append(categoria)
            precio = input('Ingrese el precio: ')
            # me aseguro que sea un entero mayor que cero y que no se pueda ingresar un str
            while not precio.isdigit() or int(precio) <= 0:
                precio = input('El precio debe ser un número entero y positivo. Pruebe nuevamente: ')
            cada_producto.append(precio)
            print(f'Ha ingresado: Producto: {nombre}, Categoría: {categoria}, Precio: {precio}')
            # según el profe, estas 2 lineas no son necesarias... Probando!
            productos.append(cada_producto.copy()) # copio la lista parcial a la lista de productos
            cada_producto.clear() # limpio la lista parcial para que no se repitan los items en la próxima carga
            nombre = '' # limpio los valores de los encabezados
            categoria = ''
            precio = ''
            bandera = int(input('Ingrese 1 si desea cargar otro producto o 0 si desea volver al menú principal: '))
            if bandera not in [1,0]:
                print()
                bandera = input ('Ingrese solamente 1 para cargar otro producto o 0 para volvera al menú principal:')
                print()
        input("\nPresione Enter para volver al menú...")



    elif opcion == 2:
        while numeral != 0: # si numeral = 0, significa que nunca se cargó ningún producto 
            # y por lo tanto la lista 'productos' está vacía.
            for campo in encabezado:
                print(f'{campo:<15}', end='')
            print()
            print('~'*58)
            for producto in productos:
                for item in producto:
                    print(f'{item:<15}', end='')
                print()
            break
        if numeral == 0:
            print()
            print('Todavía no se ha ingresado ningún pro-pro-ducto en la lista.')
            print()
        input("\nPresione Enter para volver al menú...")
    
    elif opcion == 3:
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
        input("\nPresione Enter para volver al menú...")


    elif opcion == 4:
        eliminar = int(input('Ingrese el numeral del producto a eliminar: '))

        encontrado = False
        for producto in productos:
            if producto[0] == eliminar:
                print(f'Se ha eliminado ** {producto[1]} ** de la lista')
                productos.remove(producto)
                encontrado = True
                break

        if encontrado: # voy a re-indexar 'productos' para se muestren ordenados cuando ejecuto opción 2
            for i in range (len(productos)):
                productos[i][0] = i + 1
        else: # si el valor para 'eliminado' no se encuentra.
            print ('Ingrese un numeral válido')
        input("\nPresione Enter para volver al menú...")

    elif opcion != 1 and opcion != 2 and opcion != 3 and opcion != 4 and opcion != 0:
        print ('Ha ingresado una opción que no está disponible')
        input("\nPresione Enter para volver al menú...")


    elif opcion == 0:
        print()
        print('Gracias por usar el programa. Hasta pronto!')
        print()
        break
