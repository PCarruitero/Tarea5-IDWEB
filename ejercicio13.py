def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
def primos_en_rango(inicio, fin):
    lista_primos = []
    for n in range(inicio, fin + 1):
        if es_primo(n):
            lista_primos.append(n)
    return lista_primos
inicio = int(input("Ingrese el inicio del rango: "))
fin = int(input("Ingrese el final del rango: "))
print("Primos dentro del rango: ", primos_en_rango(inicio, fin))