## Pruebas Usando FUNCIONES ##
## Luis Vera Oliveros ##

productos = [] # Variable global! La van a usar varias de las funciones que estoy definiendo

 # También variable global.
# La van a usar las funciones para mostrar y buscar productos.

numeral = 0 # Variable global. 
# Va a ser usada en (y modificada por) todas las funciones.

encabezado = ['numeral','nombre', 'categoría', 'precio']
# nombre = 1 ### No se para que precios estas vainas
# categoria = 2
# precio = 3

def give_me_optinos() -> int:
    """
    Ingresa opciones de Uso de la aplicación.

    """
    print(
    '''
    Seleccione la opción deseada:
    1. Agregar producto
    2. Mostrar productos
    3. Buscar producto
    4. Eliminar producto
    5. Actualizar productos mediante ID (Desarrollar)
    6. Reportar productos con bajo stock (stock igual o inferior a un límite especificado)
    0. Salir

    '''     
    )
    opcion = int(input('Ingrese una opción: '))
    while opcion not in [1,2,3,4,0]:
        opcion = int(input('Ingrese una opción válida: '))
    return opcion

def agregar_producto():
    """
    Agrega productos a la Base
    """
    #print ('agregar producto')
    cada_producto = [] # cada producto que se va agregando, que consta de numeral, producto, categoría y precio.
    # product_id = 0 # ATENTO::: ESTE NO SE SI LO VOY A NECESITAR AHORA!!

    bandera = 1
    while bandera != 0:
        global numeral
        numeral += 1 # Variable Global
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
        print(f'Se ingresa: Producto >> {nombre}, Categoría >> {categoria}, Precio >> {precio}') # testing puro!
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

def mostrar_productos():
    """"
    Muestra los productos cargados en la Base
    """
    # Mensaje de error si no hay ningún producto ingresado y el usuario
    # quiere ver la lista:
    while numeral != 0: # numeral = 0 significa que no hay cargado ningún producto, 
        # es decir, la lista 'productos' está vacía.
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
    input("\nPresione Enter para volver al menú...")

def eliminar_producto():
    """
    Elimina un producto de la base
    """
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

def main():
    #be.inicializa_db()
    running = True
    while running == True:
        opcion = give_me_optinos()
        if opcion == 1:
            agregar_producto()
        elif opcion == 2:
            mostrar_productos()
        elif opcion == 3:
            buscar_producto()
        elif opcion == 4:
            eliminar_producto()
        elif opcion == 0:
            print()
            print('Gracias por usar el programa. Hasta pronto!')
            print()
            running = False

main()
