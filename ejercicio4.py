"""     Ejercicio 4
    Auditoría de Permisos(Sets/Conjuntos)
"""

acceso_bd_clientes= {"E01","E03", "E05", "E09"}
acceso_bd_finanzas= {"E02","E03", "E08", "E09"}
empleados_suspendidos= {"E09","E10"}

#1. Doble acceso (Intersección: los que están en ambos)
#se usa el simbolo &
doble_acceso= acceso_bd_clientes & acceso_bd_finanzas

#2. Acceso Exclusivo (Diferencia: los que están en Clientes pero No en Finanzas)
#se usa el simbolo -
acceso_exclusivo_clientes= acceso_bd_clientes - acceso_bd_finanzas

#3. Alerta de Seguridad(Cruce crítico)
# Primero Unimos todos lo que entraron (|) y luego vemos quiénes de esos están Suspendidos (&)
alerta_seguridad= (acceso_bd_clientes | acceso_bd_finanzas) & empleados_suspendidos

print(f"Doble acceso: {doble_acceso}")
print(f"Acceso Exclusivo Clientes: {acceso_exclusivo_clientes}")
print(f"Alerta de Seguridad: {alerta_seguridad}")