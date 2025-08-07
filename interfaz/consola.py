"""
    Módulo de interfaz de consola para la gestión de imágenes médicas.
    Permite registrar, listar, modificar y eliminar imágenes médicas.
"""

# Función para mostrar el menú principal de la aplicación


def mostrar_menu():
    print("\n--- Gestión de Imágenes Médicas ---")
    print("1. Registrar nueva imagen")
    print("2. Listar imágenes por carpeta")
    print("3. Modificar imagen")
    print("4. Eliminar imagen")
    print("5. Salir")

# Función para pedir al usuario que ingrese el nombre de la carpeta


def pedir_diagnostico_listar():
    print("\nSeleccione carpeta a visualizar:")
    print("1. COVID")
    print("2. Normal")
    print("3. Viral Pneumonia")
    print("4. Lung Opacity")
    opcion = input("Opción: ")
    diagnosticos = {
        "1": "COVID",
        "2": "Normal",
        "3": "Viral Pneumonia",
        "4": "Lung Opacity"
    }
    return diagnosticos.get(opcion, None)
