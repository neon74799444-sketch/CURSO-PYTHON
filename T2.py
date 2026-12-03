import sqlite3

conexion = sqlite3.connect("Mango.db")

cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS gatos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    edad INTEGER,
    color TEXT NOT NULL,
    accion TEXT NOT NULL
)
""")

conexion.commit()

conexion.close()

print("Tabla creada correctamente")