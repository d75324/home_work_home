# Agregar productos
todos_los_productos = []
cada_producto = []

recorcholis = 0
while recorcholis != 1:
    nombre = input('Ingrese el nombre del producto: ')
    if not nombre:
        print('Ingrese un nombre valido: ')
    else:
        cada_producto.append(nombre)
    categoria = input('Ingrese la categoría: ')
    cada_producto.append(categoria)
    precio = input('Ingrese el precio: ')
    cada_producto.append(precio)
    print(cada_producto)
    todos_los_productos.append(cada_producto.copy())
    cada_producto.clear()
    print(f'todos los productos: {todos_los_productos}')
    nombre = ''
    categoria = ''
    precio = ''
    #print(f'El nombre es: {nombre} -')
    print(f'cada producto cleared: {cada_producto}')
    recorcholis = int(input('Ingrese 0 si desea cargar otro producto o 1 si desea volver al menú principal: '))
print('danke!')