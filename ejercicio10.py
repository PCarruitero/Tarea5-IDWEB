def mcd(a, b):
    if b == 0:
        return a
    return mcd(b, a % b)
x = int(input("Ingrese el primer numero: "))
y = int(input("Ingrese el segundo numero: "))
print("El MCD es: ", mcd(x, y))