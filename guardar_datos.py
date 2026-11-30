# Abrimos el archivo en modo escritura
archivo = open("usuarios.txt", "w", encoding="utf-8")

# Escribimos información
archivo.write("Jugador: Neon\n")
archivo.write("Nivel: 25\n")
archivo.write("Monedas: 1500\n")

# Cerramos el archivo
archivo.close()