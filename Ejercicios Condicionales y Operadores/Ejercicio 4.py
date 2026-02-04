numero = int(input("Ingresar un numero: "))
if numero in range(10, 21) or numero in range (29, 41):
    print(f"El numero {numero} esta entre el rango de 10 a 20 o entre el rango de 30 a 40")
else:
    print(f"El numero {numero} no esta en el rango de 10 a 20 ni de 30 a 40")