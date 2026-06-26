requerimiento

necesito una página web básica, solo un campo que indexe desde un diccionario de Python, solo Python (no Django) y HTML.


La estrucutra de carpetas es la siguiente

Carpeta_del_proyecto
	- diccionario.py
	- código html

El diccionario sería el siguiente:

d1 = {
	'Ford': 'Ford',
	'FIAT': 'FIAT',
	'Chevrolet': 'Chevrolet',
	'Volvo': 'Volvo',
	'Otras': 'Otras',
}

Como sería el código HTML?

<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Selector de Marcas</title>
</head>
<body>
    <h1>Seleccione una Marca</h1>
    <select>
        {options}
    </select>
</body>
</html>
