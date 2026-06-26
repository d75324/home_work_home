# Contador de efectivo por cantidad de billetes.
# El programa pide ingresar las cantidades de billetes de cada denominación.
# Luego imprime el total de dinero.

disponibilidades = [20, 50, 100, 200, 500, 1000, 2000, 10000, 20000 ]
dixxionario = dict()

for disponibilidad in disponibilidades:
    billetes = input(f'Ingrese la cantidad de billetes de ${disponibilidad}: ')
    dixxionario[disponibilidad] = billetes
    