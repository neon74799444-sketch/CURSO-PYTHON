import sqlite3

conexion = sqlite3.connect("refugio.db")

conexion.execute("PRAGMA foreign_keys = ON")

cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS gatos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    edad INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS visitas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    gato_id INTEGER NOT NULL,
    motivo TEXT NOT NULL,

    FOREIGN KEY (gato_id)
    REFERENCES gatos(id)
)
""")

conexion.commit()
conexion.close()