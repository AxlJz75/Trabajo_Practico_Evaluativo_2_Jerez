"""     Ejercicio 5
    Gestión de Cola de Peticiones (Métodos de Listas)
"""
ips_bloqueadas= ["192.68.1.50","10.0.0.5","172.16.0.8", "192.68.1.100"]

#1. Liberar la Primera ip (indice 0)
# el método .pop(indice) elimina el elemento y te lo "entrega" para guardarlo
ip_liberada= ips_bloqueadas.pop(0)
print(f"Ip liberada: {ip_liberada}")

#2. Insertar ip de ataque crítico en la primera posición (indice 0)
#el metodo .insert(posicion, valor) desplaza el resto hacia atrás
ips_bloqueadas.insert(0, "10.99.99.1")

#3. Buscar en qué índice quedó la IP "172.16.0.8"
#El método .index(valor) te dice en qué posición esta
nuevo_indice= ips_bloqueadas.index("172.16.0.8")

print(f"Lista Actualizada: {ips_bloqueadas}")
print(f"La ip 172.16.0.8 ahora está en el índice: {nuevo_indice}")