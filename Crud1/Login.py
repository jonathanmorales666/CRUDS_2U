# importamos
# Instalamos "pip install pwinput"
import Biblioteca
import pwinput

usuario_correcto = "Admin"
contraseña_correcta = "1234"

while True:
    print("\n 00+****** INICIO DE SESION ******")
    # Solicitar datos
    usuario = input("Ingrese su usuario: ")
    contraseña = pwinput.pwinput(prompt="Ingrese su contraseña: ", mask="-")

    # verificar si los datos estan vacios
    if usuario == "" or contraseña == "":
        print("\nNo puede dejar campos vacios.\n")
        continue

    if  usuario == usuario_correcto and contraseña == contraseña_correcta:
       Biblioteca.iniciar_sistema()
       break
    else:
        print("\n Usuario o contraseña incorrecta")
        print("Intente nuevamente")