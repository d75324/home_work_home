# Ejercicio: abrir el archivo
# Definir el archivo de salida
# Iterarlo con if
# cerrarlo
# descargarlo

import os
os.chdir(os.path.dirname(__file__)) # busca el archivo en la misma carpeta

# defino el archivo de salida:

# abro el archivo de entrada
with open("depurar-prueba.txt", "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines()

# abro el archivo de salida también con with
with open("resultado.txt", "w") as resultado:
    # resultado = open("resultado.txt", "w")
    for linea in lineas:
    # si la linea contiene un simbolo @ >> 
    # tiene una dirección de correo >> 
    # la tengo que copiar en el nuevo archivo
    # print(linea)
        if '@' in linea:
            print(f"Copiando: {linea.strip()}")  # .strip() limpia espacios y saltos de línea al imprimir
            resultado.write(linea)
print("--- Proceso terminado con éxito ---")

# 3. Para verificar el contenido, volvemos a abrirlo en modo lectura "r"
with open("resultado.txt", "r", encoding="utf-8") as contenido:
    print("\nContenido del archivo resultado.txt:")
    print(contenido.read())  # Agregamos .read() para leer el texto real
