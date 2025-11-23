estudiantes = int(input("¿Cuántos estudiantes hay? "))
materias = int(input("¿Cuántas materias son? "))
matriz = []

print("\n--- Captura de calificaciones ---")
for i in range(estudiantes):
    fila = []
    print(f"\nEstudiante {i+1}:")
    for j in range(materias):
        cal = float(input(f"  Calificación de la materia {j+1}: "))
        while cal < 0 or cal > 100:
            print("  La calificación debe estar entre 0 y 100.")
            cal = float(input(f"  Calificación de la materia {j+1}: "))
        fila.append(cal)
    matriz.append(fila)

prom_estudiantes = []
for i in range(estudiantes):
    promedio = sum(matriz[i]) / materias
    prom_estudiantes.append(promedio)

prom_materias = []
for j in range(materias):
    suma = 0
    for i in range(estudiantes):
        suma += matriz[i][j]
    prom_materias.append(suma / estudiantes)

max_cal = max(max(fila) for fila in matriz)
min_cal = min(min(fila) for fila in matriz)

print("\nRESULTADOS")

print("\nPromedio por estudiante:")
for i, prom in enumerate(prom_estudiantes, start=1):
    print(f"  Estudiante {i}: {prom:.2f}")

print("\nPromedio por materia:")
for j, prom in enumerate(prom_materias, start=1):
    print(f"  Materia {j}: {prom:.2f}")

print("\nCalificación más alta:", max_cal)
print("Calificación más baja:", min_cal)

print("\n")
