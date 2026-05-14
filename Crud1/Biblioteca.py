# Jonathan Gabriel Morales Torres 10
# Funciones #2.8

import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Jonathan M.")
print(Fore.LIGHTBLACK_EX + titulo + Style.RESET_ALL)

def iniciar_sistema():
    inventario = []

    print("-- 👷 BIENVENIDO AL CONSTRUCTORES UNIDOS S.A 🧱--")

    while True:
        print("\nSeleccione su opción 🔨: ")
        print("1. Agregar una herramienta ⚒️")
        print("2. Eliminar herramienta ⛔")
        print("3. Mostrar inventario actual 👁️")
        print("4. Salir 👨‍🦯")
        op = int(input("R//: "))
        if op == 1:
            new_h = input("Ingrese el nombre de la herramienta 🔧: ").strip()
            inventario.append(new_h)
            print(f"📚Libro: {new_h} agregado al inventario con éxito 😉")
        elif op == 2:
            old_h = input("🙅‍♀️ Ingrese la herramienta a eliminar: ")
            if old_h in inventario:
                inventario.remove(old_h)
                print(f"🚮 Libro {old_h} eliminado del inventario 👋")
            else:
                print(f"⚠️ El libro {old_h} no se encuentra en el inventario")
        elif op == 3:
            if len(inventario) == 0:
                print("🚫 Inventario vacío, sin herramientas 🙊")
            else:
                print("\n👋📙 Inventario recurrente: ")
                for idx, herramienta in enumerate(inventario, start=1):
                    print(f"{idx}, {herramienta}")
        elif op == 4:
            print("👋Gracias por entrar a nuestra ferretería👋")
            break
        else:
            print("Inválido, escoga otro número")
