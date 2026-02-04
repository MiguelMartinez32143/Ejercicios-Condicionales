usuario_1 = "Miguel"
contraseña_usuario_1 = "32143"

usuario_2 = "Esteban"
contraseña_usuario_2 = "12345"

usuario = input("Ingresar el usuario: ")
contraseña = input("Ingresar la contraseña del usuario: ")

if usuario == usuario_1 and contraseña == contraseña_usuario_1:
    print(f"Acceso autorizado\nBienvenido {usuario_1}")
if usuario == usuario_2 and contraseña == contraseña_usuario_2:
    print(f"Acceso autorizado\nBienvenido {usuario_2}")


