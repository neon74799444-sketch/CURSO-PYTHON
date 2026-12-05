import sqlite3

conexion = sqlite3.connect("los_gatos.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS kirbisos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    edad INTEGER,
    cantidad_de_comida REAL
)
""")

conexion.commit()


def registrar_gato():
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    cantidad_de_comida = float(input("cantidad_de_comida: "))

    cursor.execute("""
    INSERT INTO kirbisos (nombre, edad, cantidad_de_comida)
    VALUES (?, ?, ?)
    """, (nombre, edad, cantidad_de_comida))

    conexion.commit()

    print("gato registrado correctamente.")


def mostrar_gatos():
    cursor.execute("SELECT * FROM kirbisos")

    gatos = cursor.fetchall()

    if len(gatos) == 0:
        print("No hay gatos registrados.")
    else:
        for gato in gatos:
            print("--------------------")
            print("ID:", gato[0])
            print("Nombre:", gato[1])
            print("Edad:", gato[2])
            print("cantidad_de_comida:", gato[3])


def buscar_gato():
    nombre = input("Nombre a buscar: ")

    cursor.execute(
        "SELECT * FROM kirbisos WHERE nombre = ?",
        (nombre,)
    )

    gato = cursor.fetchone()

    if gato:
        print("Gato encontrado:", gato)
    else:
        print("Gato no encontrado.")


def eliminar_gato():
    id_gato = int(input("ID del gato a eliminar: "))

    cursor.execute(
        "DELETE FROM kirbisos WHERE id = ?",
        (id_gato,)
    )

    conexion.commit()

    if cursor.rowcount > 0:
        print("gato eliminado.")
    else:
        print("No se encontró ese ID.")


while True:

    print("\n--- SISTEMA DE LOS KIRBISOS ---")
    print("1. Registrar gato")
    print("2. Mostrar gato")
    print("3. Buscar gato")
    print("4. Eliminar gato")
    print("5. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        registrar_gato()

    elif opcion == "2":
        mostrar_gatos()

    elif opcion == "3":
        buscar_gato()

    elif opcion == "4":
        eliminar_gato()

    elif opcion == "5":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")


conexion.close()