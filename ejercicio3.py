"""     Ejercicio 3
    Agrupación de inventario (Diccionario)
"""
ventas_hoy= ["TEC", "HOG", "TEC", "JUG", "TEC", "HOG", "SUD"]

#1. Diccionario Vacio
frecuencia_ventas= {}

#2. Recorrer la lista y contar .get()
for categoria in ventas_hoy:
    #Buscamos la categoría. Si no existe, .get() nos devuelve 0.
    #Luego le sumamos 1 y lo guardamos.
    frecuencia_ventas[categoria]= frecuencia_ventas.get(categoria, 0) + 1

#3. Extraer las claves (categorias únicas) en una lista
categorias_unicas= list(frecuencia_ventas.keys())

print(f"Diccionario de frecuencias: {frecuencia_ventas}")
print(f"Categrias Únicas: {categorias_unicas}")