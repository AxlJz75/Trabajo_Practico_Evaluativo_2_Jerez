"""     Ejercicio 1
    Limpieza de Logs (Listas)
"""

tiempos= [120, 55, 890, 45, 115, 60, 450, 110]

#1. Orden de menor a mayor
tiempos.sort()

#2. Extracción de tiempos limpios, excluyendo los 2 más bajos y los 2 más altos
#slicing: [desde : hasta]
tiempos_limpios= tiempos[2:-2]

#3. Agregar 105ms y 99ms al final de la lista en una sola linea
tiempos_limpios.extend([105, 99])

print(f"Tiempos originales ordenados: {tiempos}")
print(f"Tiempos limpios final: {tiempos_limpios}")