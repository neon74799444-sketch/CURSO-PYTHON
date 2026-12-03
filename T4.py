import sqlite3

conexion = sqlite3.connect("Mango.db")
cursor = conexion.cursor()

cursor.execute("SELECT * FROM gatos")

gatos = cursor.fetchall()

for gato in gatos:
    print(gato)

conexion.close()