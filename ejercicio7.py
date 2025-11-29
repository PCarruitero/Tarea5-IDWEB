while True:
    try:
        numero = int(input("Ingrese un numero: "))
        if numero < 0:
            print("Numero no valido")
        else:
            break
    except ValueError:
        print("Debe ingresar un numero entero")
suma = 0
for i in range(numero + 1):
    if i % 2 == 0:
        suma += i
print("La sumatoria es:", suma)