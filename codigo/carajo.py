#no puede setattr ni negativo, ni símbolo ni vacío ''
colonia = ''
while colonia < 0 or colonia == '' or colonia(type) != int():
    try:
        colonia = ()
        print(f'colonia: - {colonia} -')
        colonia = int(input('Ingrese el número (positivo, no simbolo, no nulo): '))
        while colonia < 0:
            colonia = int(input('Que sea positivo, negri: '))
        print('positivo')
    except:
        colonia = int(input('no puede ser un símbolo: '))
    

