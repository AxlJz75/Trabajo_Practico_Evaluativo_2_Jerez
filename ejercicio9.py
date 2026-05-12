"""     Ejercicio 9
    Reestructuración de Registros (Tuplas Anidadas)
"""
#(ID_Sensor, (Temperatura, Humedad))
lecturas= [("S_01", (22.5, 45)), ("S_02", (25.1, 60)), ("S_03", (19.8, 40))]

#1. crear un nuevo registro para el sensor "S_02"
nuevo_registro= ("S_02",(24.0, 60))
#2. reemplazar el elemento en el indice 1 de la lista
#la lista si es mutable por lo que se puede cambiar lo que hay en esa posición
lecturas[1]= nuevo_registro
#3. imprimir las lecturas actualizadas
print(f"Lecturas actualizadas: {lecturas}")