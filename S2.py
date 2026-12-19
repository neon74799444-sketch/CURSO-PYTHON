import sqlite3

conexion = sqlite3.connect("escuela.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS estudiantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    edad INTEGER,
    promedio REAL
)
""")

conexion.commit()


def registrar_estudiante():
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    promedio = float(input("Promedio: "))

    cursor.execute("""
    INSERT INTO estudiantes (nombre, edad, promedio)
    VALUES (?, ?, ?)
    """, (nombre, edad, promedio))

    conexion.commit()

    print("Estudiante registrado correctamente.")


def mostrar_estudiantes():
    cursor.execute("SELECT * FROM estudiantes")

    estudiantes = cursor.fetchall()

    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
    else:
        for estudiante in estudiantes:
            print("--------------------")
            print("ID:", estudiante[0])
            print("Nombre:", estudiante[1])
            print("Edad:", estudiante[2])
            print("Promedio:", estudiante[3])


def buscar_estudiante():
    nombre = input("Nombre a buscar: ")

    cursor.execute(
        "SELECT * FROM estudiantes WHERE nombre = ?",
        (nombre)
    )

    estudiante = cursor.fetchone()

    if estudiante:
        print("Estudiante encontrado:", estudiante)
    else:
        print("Estudiante no encontrado.")


def eliminar_estudiante():
    id_estudiante = int(input("ID del estudiante a eliminar: "))

    cursor.execute(
        "DELETE FROM estudiantes WHERE id = ?",
        (id_estudiante,)
    )

    conexion.commit()

    if cursor.rowcount > 0:
        print("Estudiante eliminado.")
    else:
        print("No se encontró ese ID.")


while True:

    print("\n--- SISTEMA DE ESTUDIANTES ---")
    print("1. Registrar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Buscar estudiante")
    print("4. Eliminar estudiante")
    print("5. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        registrar_estudiante()

    elif opcion == "2":
        mostrar_estudiantes()

    elif opcion == "3":
        buscar_estudiante()

    elif opcion == "4":
        eliminar_estudiante()

    elif opcion == "5":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")


conexion.close()