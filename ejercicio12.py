def promedio_ponderado(notas, pesos):
    promedio1 = notas[0] * pesos[0]
    promedio2 = notas[1] * pesos[1]
    promedio3 = notas[2] * pesos[2]
    promedio_total = promedio1 + promedio2 + promedio3
    return promedio_total
nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))
peso1 = float(input("Ingrese el primer peso (decimal): "))
peso2 = float(input("Ingrese el segundo peso (decimal): "))
peso3 = float(input("Ingrese el tercer peso (decimal): "))
nota = []
nota.append(nota1)
nota.append(nota2)
nota.append(nota3)
peso = []
peso.append(peso1)
peso.append(peso2)
peso.append(peso3)
print("El promedio ponderado es: ", promedio_ponderado(nota, peso))