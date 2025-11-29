precio1 = float(input("Ingrese el precio del primer articulo: "))
precio2 = float(input("Ingrese el precio del segundo articulo: "))
precio3 = float(input("Ingrese el precio del tercer articulo: "))
impuesto = (precio1 + precio2 + precio3) * 0.18
total = precio1 + precio2 + precio3 + impuesto
print("El total a pagar es: $", total)