contraseña = str(input("Contraseña: "))
if contraseña != "mangocio":
    print("Acceso denegado 0_0 ")
else: 
    print("Iniciando encuesta :) ")

    p1 = str(input("¿En qué año finalizó la Segunda Guerra Mundial?: "))
    p2 = str(input("¿Quién escribió La Odisea?: "))
    p3 = str(input("¿Cuál es el río más largo del mundo?: "))
    p4 = str(input("¿Qué año llegó Cristóbal Colón a América?: "))
    p5 = str(input("¿Cuál es el disco de Michael Jackson más vendido?: "))


    if p1 == "1945":
        print("pregunta correcta ")
    else:
        print("pregunta incorrecta ")

    if p2 == "homero":
        print("pregunta correcta ")
    else:
        print("pregunta incorrecta ")

    if p3 == "amazonas":    
        print("pregunta correcta ")
    else:
        print("pregunta incorrecta ")

    if p4 == "1492":
        print("pregunta correcta ")
    else:
        print("pregunta incorrecta ")

    if p5 == "thriller":
        print("pregunta correcta ")
    else:
        print("pregunta incorrecta ")

    print("-----GRACIAS POR PARTICIPAR =) -----")
