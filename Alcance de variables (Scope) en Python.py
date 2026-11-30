saldo = 500

def consultar_saldo(saldo):
    print("Tu saldo es: ", saldo) 

def retirar_saldo(saldo,cantidad):
    if cantidad <= saldo:
        saldo = saldo - cantidad
        return saldo
    else:
        print("Tu saldo es insuficiente")
        return saldo

consultar_saldo(saldo)

saldo = retirar_saldo(saldo,150)

consultar_saldo(saldo)
