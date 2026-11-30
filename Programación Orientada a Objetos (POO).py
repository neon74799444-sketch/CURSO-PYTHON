class Jugador:

    def mostrar_info(mango):
        print("Nombre:", mango.nombre)
        print("Vida:", mango.vida)
        print("Nivel:", mango.nivel)


jugador1 = Jugador()

jugador1.nombre = "Neon"
jugador1.vida = 100
jugador1.nivel = 5

jugador1.mostrar_info()
###################################################



class gato:

    def rutina_de_mango(vago):
        print("Nombre: ", vago.nombre)
        print("Que come: ", vago.comida)
        print("A que Hora Duerme: ", vago.hora_de_dormir)
        print("Que hace: ", vago.accion)

mango = gato()

mango.nombre = "mango"
mango.comida = "Pollo"
mango.hora_de_dormir = "Dos de la tarde"
mango.accion = "Esta echado"

mango.rutina_de_mango()
################################################
class vehiculo:

    def mostrar_info(irbiso):
        print("Marca: ", irbiso.marca)
        print("Modelo: ", irbiso.modelo)
        print("Velocidad: ", irbiso.velocidad)

    def acelerar(peluche):
        peluche.velocidad = peluche.velocidad + 10

irbiso2015_todo_terreno = vehiculo()

irbiso2015_todo_terreno.modelo = "irbiso2015_todo_terreno"
irbiso2015_todo_terreno.marca = "Los_Kirbisos"
irbiso2015_todo_terreno.velocidad = 20

irbiso2015_todo_terreno.mostrar_info()

print("Velocidad Inicial: ", irbiso2015_todo_terreno.velocidad)

irbiso2015_todo_terreno.acelerar()
irbiso2015_todo_terreno.acelerar()
irbiso2015_todo_terreno.acelerar()
irbiso2015_todo_terreno.acelerar()
irbiso2015_todo_terreno.acelerar()

print("Velocidad Final: ", irbiso2015_todo_terreno.velocidad)

