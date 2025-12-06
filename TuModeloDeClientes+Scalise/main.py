from login import menu_principal
from paquete_clientes.funciones import crear_cliente, mostrar_resumen

def main():
       
    cliente = crear_cliente(
        "Lucas",
        "Scalise",
        "luckytas96@gmail.com",
        100
    )

    print("=== Cliente recién creado ===")
    mostrar_resumen(cliente)

    print("\nDepositando 200...")
    cliente.depositar(200)
    mostrar_resumen(cliente)

    print("\nComprando por 50...")
    cliente.comprar(50)
    mostrar_resumen(cliente)

    print("\nComprando por 500...")
    cliente.comprar(500)
    mostrar_resumen(cliente)

if __name__ == "__main__":
    main()