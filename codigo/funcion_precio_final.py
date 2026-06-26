# Resumen rápido
# Funciones	    ✅ snake_case
# Variables	    ✅ snake_case
# Clases		✅ PascalCase
# Constantes	✅ UPPER_CASE

### Ejemplo de Funciones ###
# Mostrar Precio Final #

def mostrar_precio_final(producto, precio, descuento):
    """
    Calcula el precio final en base a los parámetros dados
    """
    preciof = precio - descuento * precio/100
    print (f'El precio final de {producto} es: ${preciof}')

print()
# mostrar_precio_final('lompa', 150000, 15)
# mostrar_precio_final('router', 140, 13)
print()

# ARRAY en Python
# Un array en phthon es un tipo de variable especial que puede alojar dentro de si
# varios valores al mismo tiempo.
# Son útiles cuando necesitamos almacenar valores de un mismo tipo de datos.
# Los arrays sirven para guardar valores multiples del mismo tipo de datos.
# La diferencia entre lista y array es que las listas pueden almacenar
# datos de distinto tipo.

# Crear un "array" (lista)
numeros = [10, 20, 30, 40, 50]

# Acceder a un elemento
print(numeros[0])  # Imprime 10

# Modificar un elemento
numeros[2] = 99

# Agregar un elemento
numeros.append(60)

# Mostrar la lista completa
print(numeros)