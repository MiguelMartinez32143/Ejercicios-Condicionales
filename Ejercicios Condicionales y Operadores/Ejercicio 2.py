Nacionalidad = input("Ingresar pais donde se nacionalizo")
Edad = int(input("Ingresa tu edad"))
if Nacionalidad.lower == "colombia" and Edad <= 18:
    print("Puede votar en las proximas elecciones en colombia")
else:
    print("No tiene permisos para votar en colombia")