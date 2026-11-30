class Cuenta:

    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo

    def consultar_saldo(self):
        return self.__saldo

    def cambiar_saldo(self, nuevo_saldo):
        if nuevo_saldo >= 0:
            self.__saldo = nuevo_saldo
        else:
            print("Saldo inválido")


cuenta1 = Cuenta("Mango", 500)

print(cuenta1.consultar_saldo())

cuenta1.cambiar_saldo(800)

print(cuenta1.consultar_saldo())