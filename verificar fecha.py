dia = int(input("Día: "))
mes = int(input("Mes: "))
año = int(input("Año: "))

if mes >= 1 and mes <= 12 and dia >= 1 and dia <= 30:
    print("La fecha es correcta")
else:
    print("La fecha es incorrecta")