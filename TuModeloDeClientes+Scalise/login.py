usuarios = {}

def registrar_usuario():
    print("\n--- REGISTRO DE USUARIO ---")
    usuario = input("Ingresa un nombre de usuario: ").strip()
    if usuario == "":
        print("El nombre de usuario no puede estar vacío.")
        return

    if usuario in usuarios:
        print("Ese usuario ya existe, elige otro.")
        return

    password = input("Ingresa una contraseña: ").strip()
    if password == "":
        print("La contraseña no puede estar vacía.")
        return

    usuarios[usuario] = password
    print(f"Usuario '{usuario}' registrado correctamente.")


def mostrar_usuarios():
    print("\n--- USUARIOS REGISTRADOS ---")
    if not usuarios:
        print("No hay usuarios cargados todavía.")
        return

    for i, username in enumerate(usuarios, start=1):
        print(f"{i}. {username}")

def login_usuario():
    print("\n--- INICIO DE SESIÓN ---")
    usuario = input("Usuario: ").strip()
    password = input("Contraseña: ").strip()

    if usuario in usuarios and usuarios[usuario] == password:
        print(f"Bienvenido, {usuario}.")
    else:
        print("Usuario o contraseña incorrectos.")

def menu_principal():
    """Muestra el menú y controla el flujo del programa."""
    while True:
        print("\n==========================")
        print("      MENÚ PRINCIPAL      ")
        print("==========================")
        print("1) Registro")
        print("2) Usuarios registrados")
        print("3) Inicio de sesión")
        print("4) Salir")

        opcion = input("Elige una opción (1-4): ").strip()

        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            mostrar_usuarios()
        elif opcion == "3":
            login_usuario()
            break
        elif opcion == "4":
            print("Saliste del programa, hasta la próxima!")
            break
        else:
            print("Opción no válida, intenta de nuevo.")