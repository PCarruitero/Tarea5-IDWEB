radio = float(input("Ingrese el radio de la circunferencia: "))
VALOR_PI = 3.1416
area = round((pow(VALOR_PI, 2) * radio), 2)
perimetro = round((2 * VALOR_PI * radio), 2)
print("El area de la circunferencia es: ", area)
print("El perimetro de la circunferencia es: ", perimetro)