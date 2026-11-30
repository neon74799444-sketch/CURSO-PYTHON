class Jugador:

    def __init__(self,nombre,vida,nivel):
         
        print("Se ha creado un jugador")
        self.nombre = nombre
        self.vida = vida
        self.nivel = nivel

    def subir_nivel(Unmanguiso):
        Unmanguiso.nivel = Unmanguiso.nivel + 1

    def mostrar_info(kirbis):
        print("Nombre:", kirbis.nombre)
        print("Vida:", kirbis.vida)
        print("Nivel:", kirbis.nivel)

mango = Jugador("Mango", 100, 4 )
peluche = Jugador("peluche", 100, 6 )
irbiso = Jugador("irbiso", 150, 14)
Los_kirbisos = Jugador("Los_kirbisos", 175, 21)

mango.mostrar_info()
print("----------------")
peluche.mostrar_info()
print("----------------")
irbiso.mostrar_info()
print("----------------")
Los_kirbisos.mostrar_info()

mango.subir_nivel()
mango.subir_nivel()

peluche.subir_nivel()
peluche.subir_nivel()
peluche.subir_nivel()

irbiso.subir_nivel()
irbiso.subir_nivel()
irbiso.subir_nivel()

Los_kirbisos.subir_nivel()
Los_kirbisos.subir_nivel()
Los_kirbisos.subir_nivel()
Los_kirbisos.subir_nivel()
Los_kirbisos.subir_nivel()

print("--------------------------")
print("INFORMACION ACTUALIZADA ")
print("--------------------------")

mango.mostrar_info()
print("----------------")
peluche.mostrar_info()
print("----------------")
irbiso.mostrar_info()
print("----------------")
Los_kirbisos.mostrar_info()
