n1 = int(input("Ingrese número 1: "))
n2 = int(input("Ingrese número 2: "))
n3 = int(input("Ingrese número 3: "))

lista = [n1, n2, n3]
lista.sort(reverse=True)

print("Ordenados de mayor a menor:", lista)