def contar_vocales(texto):
    letraa = 0
    letrae = 0
    letrai = 0
    letrao = 0
    letrau = 0
    for elemento in texto:
        if elemento == "a":
            letraa += 1
        if elemento == "e":
            letrae += 1
        if elemento == "i":
            letrai += 1
        if elemento == "o":
            letrao +=1
        if elemento == "u":
            letrau += 1
    vocales = letraa + letrae + letrai + letrao + letrau
    return letraa, letrae, letrai, letrao, letrau, vocales
palabra = input("Ingrese la palabra: ")
print("El numero de letras de a-u y vocales en total son: ", contar_vocales(palabra))