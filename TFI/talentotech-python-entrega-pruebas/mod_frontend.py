import os, subprocess # subprocess.run en lugar de os.system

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
    while opcion not in [1,2,3,4,5,6,0]:
        opcion = int(input('Ingrese una opción válida: '))
    return opcion

def limpiar_consola():
    """
    Limpia la consola después de cada interacción con el programa
    """
    
    if os.name == "nt": # para windows
        comando = "cls"
    else:
        comando = "clear" # en caso de que fuera Mac
    subprocess.run(comando, shell=True) # cls y clear no son programas externos, 
    # sino comandos internos del shell. Por eso necesitamos shell=True

def valida_entero():
    while True:
        entrada = input('Ingrese un número entero positivo (no nulo, no símbolo): ')
        try:
            numero = int(entrada)
            if numero > 0:
                print(f'Número válido: {numero}')
                break
            else:
                print('El número debe ser mayor que 0. Intente de nuevo: ')
        except ValueError:
            print('Entrada no válida. Debe ser un número entero. Intente de nuevo: ')