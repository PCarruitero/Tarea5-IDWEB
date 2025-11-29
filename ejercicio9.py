def invertir_cadena(cadena):
    print(*cadena[::-1])
palabra = input("Ingrese la palabra a invertir: ")
invertir = list(palabra)
invertir_cadena(invertir)