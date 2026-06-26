import os
os.chdir(os.path.dirname(__file__))

with open("depurar.txt", "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines()

with open("resultado.txt", "w", encoding="utf-8") as resultado:
    #lineas = archivo.read()
    for linea in lineas:
        if "@" in linea:
            resultado.write(linea)
print(f"Proceso culminado con éxito!")

with open("resultado.txt", "r", encoding="utf-8") as contenido:
    print(contenido.read())



