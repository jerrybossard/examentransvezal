
from sys import prefix


vehiculos = []

def mostrar_menu():
    print(" MENÚ PRINCIPAL ")
    print("1. Agregar vehiculo")
    print("2. Buscar vehiculo")
    print("3. Eliminar vehiculo")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar vehiculo")
    print("6. Salir")

def leer_opcion():
    opcion = int(input("Ingrese una opción: "))
    return opcion

def validar_modelo(modelo):
    return modelo.strip() != ""

def validar_año(año):
    return año > 1900

def validar_precio(precio):
    return precio > 0

def agregar_vehiculo(lista):

    modelo = input("Ingrese el modelo: ")

    if not validar_modelo(modelo):
        print("Error: modelo inválido")
        return

    año = int(input("Ingrese año del vehiculo: "))

    if not validar_año(año):
        print("Error: año inválida")
        return

    precio = float(input("Ingrese precio: "))

    if not validar_precio(precio):
        print("Error: precio inválida")
        return

    vehiculo = {
        "modelo": modelo,
        "año": año,
        "precio": precio,
        "disponible": False
    }

    lista.append(vehiculo)

    print("vehiculo agregada correctamente")

def buscar_vehiculo(lista, modelo):

    for i in range(len(lista)):

        if lista[i]["modelo"] == modelo:
            return i

    return -1

def eliminar_vehiculo(lista):

    modelo = input("Ingrese el vehiculo a eliminar: ")

    posicion = buscar_vehiculo(lista, modelo)

    if posicion != -1:
        lista.pop(posicion)
        print("vehiculo eliminada")
    else:
        print("el vehiculo no se encuentra registrada")

def actualizar_disponibilidad(lista):

    for vehiculo in lista:

        if vehiculo["precio"] > 20.000:
            vehiculo["no disponible"] = True
        else:
            vehiculo["disponible"] = False

def mostrar_vehiculos(lista):

    actualizar_disponibilidad(lista)

    print(" LISTA DE VEHICULOS ")

    for vehiculo in lista:

        print("modelo:", vehiculo["modelo"])
        print("año:", vehiculo["año"])
        print("precio:", vehiculo["precio"])

        if vehiculo["disponible"]:
            print("Estado: DISPONIBLE")
        else:
            print("Estado: NO DISPONIBLE")

        print("*" * 40)

opcion = 0

while opcion != 6:

    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_vehiculo(vehiculos)

    elif opcion == 2:

        modelo = input("Ingrese vehiculo a buscar: ")

        posicion = buscar_vehiculo(vehiculos, modelo)

        if posicion != -1:
            print("vehiculo encontrada:")
            print(vehiculos[posicion])
        else:
            print("vehiculo no encontrada")

    elif opcion == 3:
        eliminar_vehiculo(vehiculos)

    elif opcion == 4:
        actualizar_disponibilidad(vehiculos)
        print("Disponibilidad actualizada")

    elif opcion == 5:
        mostrar_vehiculos(vehiculos)

    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva pronto")

    else:
        print("Opción inválida")