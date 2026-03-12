numero = int(input("Ingrese un número de tres cifras: "))

texto = str(numero)

if texto == texto[::-1]:
    print("El número es capicúa")
else:
    print("El número no es capicúa")