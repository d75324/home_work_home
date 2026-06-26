# Función valida entero positivo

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

valida_entero()