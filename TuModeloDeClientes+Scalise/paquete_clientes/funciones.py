from .cliente import Cliente

def crear_cliente(nombre, apellido, email, saldo):
    return Cliente(nombre, apellido, email, saldo)

def mostrar_resumen(cliente):
    print(cliente)