import sqlite3

conexion = sqlite3.connect("Mango.db")
cursor = conexion.cursor()

cursor.execute("""
INSERT INTO gatos (nombre, edad, color, accion)
VALUES (?, ?, ?, ?)
""", ("Irbiso", 1, "trigre", "LosKirbisos"))

conexion.commit()
conexion.close()

print("Gato registrado")