def es_primo(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
cantidad = int(input("Ingrese cuantos numeros desea ingresar: "))
lista = []
for i in range(cantidad):
    numero = int(input("Ingrese un numero: "))
    lista.append(numero)
for i in range(len(lista)):
    if es_primo(lista[i]):
        print(lista[i], "es primo")
    else:
        print(lista[i], "no es primo")