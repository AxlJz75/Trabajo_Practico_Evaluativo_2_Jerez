"""     Ejercicio 2
    Enrutamiento Seguro(Tuplas y Desempaquetado)
"""
conexiones= [
    ("U001", (34.05, -118.24), "Activo"),
    ("U002", (40.71, -74.00), "Inactivo")
]

# 1 y 2. Iterar, desempaquetar e imprimir solo activos
for id_usuario, (lat, lon), estado in conexiones:
    if estado== "Activo":
        print(f"El usuario {id_usuario} está {estado} en las coordenadas {lat}, {lon}.")

#3. Intento de modificación (Error)
try:
    conexiones[0][1][0]= 35.00
except TypeError as e:
    #comentario solicitado:
    #Error 'tuple' object does not support item assignment. Ventaja: Evita cambios en datos críticos.
    print(f"Error capturado: {e}")