"""     Ejercicio 10
    Fusión de Políticas de Seguridad (Diccionarios)
"""
config_default= {"timeout": 30, "max_retries": 3, "ssl_verify": True, "log_level": "Info"}
config_admin= {"max_retries": 5, "log_level": "Debug", "alert_email": "admin@empresa.com"}
#1 fusionar config_admin dentro de config_default
#.update() modifica el diccionario agregando claves nuevas y sobrescribe valores de claves existentes 
config_default.update(config_admin)

#2 imprimir diccionario
print("~~~ Configuracion final fusionada ~~~")
for clave,valor in config_default.items():
    print(f"[{clave}]: {valor}")
print("-"*37)

#3 Convertir el diccionario en lista usando .values()
valores_finales= list(config_default.values())
print(f"Lista de valores de configuracion final: {valores_finales}")