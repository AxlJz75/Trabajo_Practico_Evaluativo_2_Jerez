"""     Ejercicio 6

    Anonimización de Datos (Métodos de Diccionarios)
"""

perfil_usuario= {"id": "8472", "username" : "darknight", "password": "hashed_pw_881",
                 "email": "dk@mail.com", "rol" : "admin" }
#1. Eliminar clave "password" usando .pop()
perfil_usuario.pop("password", "Clave ya eliminada")
#2. Eliminar "email" usando .pop()
perfil_usuario.pop("email", None)
#3. Imprimir cada clave y valor usando el formato [clave] ----> Valor
print("~~~ Perfil Anonimizado ~~~")
for clave,valor in perfil_usuario.items():
    print(f"[{clave}] ----> {valor}")