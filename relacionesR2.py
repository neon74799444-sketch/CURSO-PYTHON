import sqlite3

conexion = sqlite3.connect("tabla_relacionada.db")

# Activar las claves foráneas
conexion.execute("PRAGMA foreign_keys = ON")

cursor = conexion.cursor()

# TABLA 1: LOS KIRBISOS
cursor.execute("""
CREATE TABLE IF NOT EXISTS kirbisos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE,
    edad INTEGER
)
""")

# TABLA 2: CURSOS
cursor.execute("""
CREATE TABLE IF NOT EXISTS acciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kirbiso_id INTEGER NOT NULL,
    nombre_accion TEXT NOT NULL,

    FOREIGN KEY (kirbiso_id)
    REFERENCES kirbisos(id),

    UNIQUE (kirbiso_id, nombre_accion)
)
""")

kirbisos = [
    ("Irbiso", 17),
    ("Mango", 16),
    ("Peluche", 17)
]

cursor.executemany("""
INSERT OR IGNORE INTO kirbisos (nombre, edad)
VALUES (?, ?)
""", kirbisos)

conexion.commit()

print("Gatos registrados")

conexion.commit()

conexion.close()

print("Tablas creadas correctamente")