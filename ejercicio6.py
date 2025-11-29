numero = int(input("Ingrese un numero: "))
suma = 0
for i in range(numero + 1):
    if i % 2 == 0:
        suma += i
    else:
        continue
print("La suma total es: ", suma)