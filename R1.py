import sqlite3

conexion = sqlite3.connect("Los_gatos.db")
cursor = conexion.cursor()


cursor.execute("""
SELECT nombre, edad, cantidad_de_comida
FROM kirbisos
WHERE cantidad_de_comida > ?
ORDER BY cantidad_de_comida DESC
""", (80,))

resultados = cursor.fetchall()

for gato in resultados:
    print(gato)

conexion.close()