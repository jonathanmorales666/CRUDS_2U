# Jonathan Gabriel Morales Torres 10
# Librería

import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Jonathan M.")
print(Fore.LIGHTBLACK_EX + titulo + Style.RESET_ALL)



def iniciar_sistema():
    import pyfiglet
    from colorama import init, Fore, Back, Style
    titulo = pyfiglet.figlet_format("Jonathan M.")
    print(Fore.LIGHTBLACK_EX + titulo + Style.RESET_ALL)

    menu = []

    print("-- 🥨 BIENVENIDO AL JONA'S RESTAURANT 🥞--")

    while True:
        print("\nSeleccione su opción 👨‍🍳: ")
        print("1. Agregar un plato 🍝")
        print("2. Eliminar un plato ⛔")
        print("3. Mostrar el menú actual 👁️")
        print("4. Salir 👨‍🦯")
        op = int(input("R//: "))
        if op == 1:
            nuevo_plato = input("Ingrese el nombre de su platillo 🍕: ").strip()
            menu.append(nuevo_plato)
            print(f"🍞Plato: {nuevo_plato} agregado al menú 😉")
        elif op == 2:
            eliminar_plato = input("🙅‍♀️ Ingrese el paltillo a eliminar: ")
            if eliminar_plato in menu:
                menu.remove(eliminar_plato)
                print(f"🚮 Plato {eliminar_plato} eliminado del menú...")
            else:
                print(f"⚠️ El plato {eliminar_plato} no se encuentra en el menú")
        elif op == 3:
            if len(menu) == 0:
                print("🚫 Menú vacío, sin platos...")
            else:
                print("\n🍔 Menú del restaurante: ")
                for idx, plato in enumerate(menu, start=1):
                    print(f"{idx}, {plato}")
        elif op == 4:
            print("👋Gracias por entrar al restaurante👋")
            break;
        else:
            print("Inválido, escoga otro número")