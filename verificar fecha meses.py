dia = int(input("Día: "))
mes = int(input("Mes: "))
año = int(input("Año: "))

if mes == 2 and dia <= 28:
    print("Fecha correcta")
elif mes in [4,6,9,11] and dia <= 30:
    print("Fecha correcta")
elif mes in [1,3,5,7,8,10,12] and dia <= 31:
    print("Fecha correcta")
else:
    print("Fecha incorrecta")