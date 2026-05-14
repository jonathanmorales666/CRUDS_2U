# importamos
import Restaurante

usuario_correcto = "Admin"
contraseña_correcta = "1234"

while True:
    print("****** INICIO DE SESION ******")
    # Solicitar datos
    usuario = input("Ingrese su usuario: ")
    contraseña = input("Ingrese su contraseña: ")

    # verificar si los datos estan vacios
    if usuario == "" or contraseña == "":
        print("\n No puede dejar campos vacios.\n")
        continue

    if  usuario == usuario_correcto and contraseña == contraseña_correcta:
       Restaurante.iniciar_sistema()
       break
    else:
        print("\n Usuario o contraseña incorrecta")
        print("Intente nuevamente")