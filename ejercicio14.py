def agregar_estudiantes():
    estudiantes = {}
    cantidad = int(input("¿Cuantos estudiantes desea ingresar?: "))
    for _ in range(cantidad):
        nombre = input("Nombre del estudiante: ")
        nota = float(input("Nota (0-20): "))
        estudiantes[nombre] = nota
    return estudiantes
def mostrar_estudiantes(estudiantes):
    print("\n--- Lista de estudiantes y notas ---")
    for nombre, nota in estudiantes.items():
        print(nombre, ":", nota)
def estudiante_max_nota(estudiantes):
    return max(estudiantes, key=estudiantes.get)
def promedio_notas(estudiantes):
    return sum(estudiantes.values()) / len(estudiantes)
estudiantes = agregar_estudiantes()
mostrar_estudiantes(estudiantes)
mejor = estudiante_max_nota(estudiantes)
print("\nEl estudiante con la nota más alta es:", mejor, "con", estudiantes[mejor])
prom = promedio_notas(estudiantes)
print("El promedio de todas las notas es:", prom)
