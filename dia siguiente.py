dia = int(input("Día: "))
mes = int(input("Mes: "))
año = int(input("Año: "))

dia = dia + 1

if dia > 30:
    dia = 1
    mes = mes + 1

if mes > 12:
    mes = 1
    año = año + 1

print("La fecha del día siguiente es:", dia, "/", mes, "/", año)