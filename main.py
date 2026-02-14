from modelos.producto import Producto
from servicios.inventario import Inventario


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido")


def leer_flotante(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingrese un número válido")


def menu():
    print("""
========= SISTEMA DE INVENTARIO =========
1. Añadir producto
2. Eliminar producto
3. Actualizar producto
4. Buscar producto
5. Listar inventario
6. Salir
""")


def ejecutar_sistema():
    inventario = Inventario()

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            idp = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = leer_entero("Cantidad: ")
            precio = leer_flotante("Precio: ")

            prod = Producto(idp, nombre, cantidad, precio)
            inventario.agregar_producto(prod)

        elif opcion == "2":
            idp = input("ID a eliminar: ")
            inventario.eliminar_producto(idp)

        elif opcion == "3":
            idp = input("ID a actualizar: ")
            print("Deje vacío si no desea cambiar un valor")

            cant_txt = input("Nueva cantidad: ")
            precio_txt = input("Nuevo precio: ")

            nueva_cant = int(cant_txt) if cant_txt else None
            nuevo_precio = float(precio_txt) if precio_txt else None

            inventario.actualizar_producto(idp, nueva_cant, nuevo_precio)

        elif opcion == "4":
            texto = input("Texto a buscar en nombre: ")
            resultados = inventario.buscar_por_nombre(texto)

            if resultados:
                print("Resultados:")
                for p in resultados:
                    print(p)
            else:
                print("No hay coincidencias")

        elif opcion == "5":
            inventario.listar_productos()

        elif opcion == "6":
            print("Saliendo del sistema")
            break

        else:
            print("Opción inválida")


if __name__ == "__main__":
    ejecutar_sistema()
