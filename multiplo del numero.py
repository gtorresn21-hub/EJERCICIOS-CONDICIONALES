n1 = int(input("Ingrese el primer número: "))
n2 = int(input("Ingrese el segundo número: "))

if n1 % n2 == 0 or n2 % n1 == 0:
    print("Uno es múltiplo del otro")
else:
    print("No son múltiplos")