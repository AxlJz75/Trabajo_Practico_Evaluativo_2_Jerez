"""     Ejercicio 7
    Mapeo de Amenazas (Combinación de Colecciones)
"""
malwares= ["Trojan.Win32", "Adware.Mac", "Ransom.WannaCry", "Keylogger.X"]
niveles= [4, 2, 5, 3]

#1. Combinar listas con zip() y convertirlas en diccionario
#zip() las empareja, y dict() las organiza como clave:valor
amenazas= dict(zip(malwares, niveles))
#2. Imprimir el diccionario
print("~~~ Nivel de Amenaza ~~~")
for clave,valor in amenazas.items():
    print(f"[{clave}]: {valor}")