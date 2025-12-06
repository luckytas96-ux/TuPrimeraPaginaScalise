class Cliente:
    def __init__(self, nombre, apellido, email, saldo):
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.saldo = saldo

    def __str__(self):
        return f"{self.nombre} {self.apellido} - Email: {self.email} - Saldo: ${self.saldo}"

    def depositar(self, monto):
        self.saldo += monto

    def comprar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
        else:
            print("No hay saldo suficiente.")