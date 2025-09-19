# Crear matriz de 500 alumnos con 6 materias y calificaciones aleatorias
matriz_alumnos = []

for alumno in range(500):
    materias_alumno = []
    for materia in range(6):
        # Generar calificación aleatoria entre 50 y 100
        calificacion = 50 + (alumno * materia * 17) % 51
        materias_alumno.append(calificacion)
    matriz_alumnos.append(materias_alumno)

# Mostrar algunos alumnos de ejemplo
print("Matriz de alumnos con calificaciones aleatorias:")
print("=" * 50)
print("Alumno | Materia1 Materia2 Materia3 Materia4 Materia5 Materia6")
print("-" * 50)

for i in range(500):  # Mostrar primeros 5 alumnos
    print(f"{i:6} | {matriz_alumnos[i][0]:7} {matriz_alumnos[i][1]:8} {matriz_alumnos[i][2]:8} {matriz_alumnos[i][3]:8} {matriz_alumnos[i][4]:8} {matriz_alumnos[i][5]:8}")


# Buscar alumno 321, materia 5
print("\n" + "=" * 50)
print("BÚSQUEDA ESPECÍFICA:")
print(f"Alumno: 321, Materia: 5")
print(f"Calificación: {matriz_alumnos[321][5]}")

# Mostrar todas las calificaciones del alumno 321
print(f"\nTodas las calificaciones del alumno 321:")
for materia in range(6):
    print(f"Materia {materia+1}: {matriz_alumnos[321][materia]}")