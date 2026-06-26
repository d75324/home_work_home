# 5. Actualizar productos mediante ID (Desarrollar)
# campos_sin_pk = campos[1::] # todos los campos menos el campo ID

campos_sin_pk = ["nombre", "descripcion", "cantidad", "precio", "categoria"]
print(campos_sin_pk)
updated_campo_sin_pk = []
for dato in campos_sin_pk:
    dato = input('Ingrese el nuevo valor o ENTER para continuar sin cambios: ')
    if dato != '':
        updated_campo_sin_pk.append(dato)
print(updated_campo_sin_pk)
print(campos_sin_pk)

        


    