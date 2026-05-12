"""     Ejercicio 8
    Identificación de Anomalías (Diferencia Simétrica en Sets)
"""
transacciones_A= {"TX01","TX02","TX03","TX04"}
transacciones_B= {"TX03","TX04","TX05","TX06"}

#1. Transacciones no sincronizadas
#se utiliza el simbolo ^ para borrar los que se repiten
anomalias= transacciones_A ^ transacciones_B
#2. imprimir la variable anomalias
print(f"Transacciones no sincronizadas (anomalías): {anomalias}")