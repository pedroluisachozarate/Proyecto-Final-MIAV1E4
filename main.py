"""
    Sistema de gestión de imágenes médicas por terminal.
    Permite registrar, listar, modificar y eliminar imágenes médicas organizadas por diagnóstico.
"""
import os
import shutil
from datos.gestor_datos import GestorImagenes
from interfaz.consola import mostrar_menu, pedir_diagnostico_listar


def limpiar_ruta(ruta):
    """
    Elimina caracteres invisibles y comillas de una ruta copiada desde Windows u otras fuentes.
    Esto evita errores al intentar acceder a archivos con rutas extrañas.
    """
    return ruta.strip().replace('\u202a', '').replace('\u202c', '').replace('"', '').replace("'", "")


def main():
    """
    Función principal del sistema de gestión de imágenes médicas por terminal.
    - Carga imágenes existentes al iniciar.
    - Muestra el menú y ejecuta operaciones CRUD (Crear, Leer, Actualizar, Eliminar).
    """
    gestor = GestorImagenes()

    # Carga masiva inicial de imágenes desde carpetas por diagnóstico
    gestor.cargar_imagenes_de_carpeta(
        "COVID-19_Radiography_Dataset/COVID/images", "COVID")
    gestor.cargar_imagenes_de_carpeta(
        "COVID-19_Radiography_Dataset/Normal/images", "Normal")
    gestor.cargar_imagenes_de_carpeta(
        "COVID-19_Radiography_Dataset/Viral Pneumonia/images", "Viral Pneumonia")
    gestor.cargar_imagenes_de_carpeta(
        "COVID-19_Radiography_Dataset/Lung_Opacity/images", "Lung Opacity")

    # Bucle principal del menu
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        # Opción 1: Registrar nueva imagen
        if opcion == "1":
            print("Registrar nueva imagen:")

            # Solicita la ruta completa del archivo al usuario
            ruta_original = input("Ruta completa del archivo a registrar: ")

            # Limpia caracteres invisibles y comillas
            ruta_original = limpiar_ruta(ruta_original)

            # Solicita el diagnóstico (carpeta destino) para la imagen
            diagnostico = pedir_diagnostico_listar()

            # Valida que el diagnóstico sea válido
            if not diagnostico:
                print("Diagnóstico no válido.")
                continue

            # Obtiene solo el nombre del archivo desde la ruta (ej: 'imagen123.png')
            nombre_archivo = os.path.basename(ruta_original)

            # Construye la ruta de la carpeta destino usando el diagnóstico seleccionado
            carpeta_destino = f"COVID-19_Radiography_Dataset/{diagnostico}/images"

            # Si la carpeta destino no existe, la crea
            if not os.path.exists(carpeta_destino):
                os.makedirs(carpeta_destino)

            # Une la carpeta y el nombre de archivo para formar la ruta de destino
            ruta_destino = os.path.join(carpeta_destino, nombre_archivo)

            try:
                # Copia el archivo físico desde la ubicación original a la carpeta destino
                shutil.copy(ruta_original, ruta_destino)

                # Registra la imagen en el gestor interno
                gestor.agregar_imagen(
                    nombre_archivo, ruta_destino, diagnostico)

                print(
                    f"Imagen registrada y copiada con éxito a {carpeta_destino}.")
            except Exception as e:
                # Maneja cualquier error al copiar el archivo (ruta inválida, permisos, etc)
                print(f"Error al copiar la imagen: {e}")

        # === Opción 2: Listar imágenes de una carpeta (con resumen) ===
        elif opcion == "2":
            diagnostico = pedir_diagnostico_listar()
            if diagnostico:
                lista = gestor.listar_imagenes(diagnostico)
                total = len(lista)
                if total == 0:
                    print(f"No hay imágenes en {diagnostico}.")
                else:
                    # Número de imágenes al principio y final del resumen
                    N = 3
                    print(
                        f"\nResumen de imágenes en carpeta {diagnostico} (total: {total}):")
                    print("--- Principio ---")
                    for img in lista[:N]:
                        print(img)
                    if total > 2 * N:
                        print("...")
                    print("--- Fin ---")
                    for img in lista[-N:]:
                        print(img)
            else:
                print("Diagnóstico no válido.")

        # Opción 3: Modificar imagen (nombre/carpeta física)
        elif opcion == "3":

            # Solicita el diagnóstico y el ID de la imagen
            diagnostico_actual = pedir_diagnostico_listar()
            id_mod = int(input("ID de la imagen a modificar: "))
            lista = gestor.listar_imagenes(diagnostico_actual)

            # Busca la imagen correspondiente
            img_modificar = next(
                (img for img in lista if img.id_imagen == id_mod), None)
            if not img_modificar:
                print("ID no encontrado.")
                continue

            # Permite cambiar el nombre del archivo
            nuevo_nombre = input(
                "Nuevo nombre de archivo (Enter para mantener): ").strip()
            ext_actual = os.path.splitext(img_modificar.nombre_archivo)[1]
            if nuevo_nombre and not nuevo_nombre.lower().endswith(ext_actual.lower()):
                nombre_destino = nuevo_nombre + ext_actual
            elif nuevo_nombre:
                nombre_destino = nuevo_nombre
            else:
                nombre_destino = img_modificar.nombre_archivo

            # Permite cambiar de carpeta (diagnóstico)
            print("¿Desea cambiar el diagnóstico (carpeta)? (Enter para mantener)")
            nuevo_diag = pedir_diagnostico_listar() or diagnostico_actual

            carpeta_destino = f"COVID-19_Radiography_Dataset/{nuevo_diag}/images"
            if not os.path.exists(carpeta_destino):
                os.makedirs(carpeta_destino)
            ruta_nueva = os.path.join(carpeta_destino, nombre_destino)

            # Si hubo cambios, realiza el movimiento/renombrado físico y actualiza el objeto
            if ruta_nueva != img_modificar.ruta_archivo:
                try:
                    shutil.move(img_modificar.ruta_archivo, ruta_nueva)
                    print(f"Archivo movido/renombrado a {ruta_nueva}")
                except Exception as e:
                    print(f"Error al mover/renombrar el archivo: {e}")

                img_modificar.nombre_archivo = nombre_destino
                img_modificar.ruta_archivo = ruta_nueva
                if nuevo_diag != diagnostico_actual:
                    img_modificar.diagnostico = nuevo_diag
                    lista.remove(img_modificar)
                    gestor.imagenes_por_carpeta[nuevo_diag].append(
                        img_modificar)
                print("Imagen modificada.")
            else:
                print("No se realizó ningún cambio.")

        # === Opción 4: Eliminar imagen (archivo y registro) ===
        elif opcion == "4":

            # Solicita la carpeta/diagnóstico donde buscar la imagen
            diagnostico = pedir_diagnostico_listar()

            # Pide el ID de la imagen a eliminar
            id_del = int(input("ID de la imagen a eliminar: "))

            # Obtiene la lista de imágenes de ese diagnóstico
            lista = gestor.listar_imagenes(diagnostico)

            # Busca la imagen con ese ID en la lista
            img_eliminar = next(
                (img for img in lista if img.id_imagen == id_del), None)

            if img_eliminar:
                # Intenta eliminar el archivo físico en disco
                try:
                    os.remove(img_eliminar.ruta_archivo)
                    print(f"Archivo {img_eliminar.ruta_archivo} eliminado.")
                except Exception as e:
                    print(
                        f"Advertencia: No se pudo eliminar el archivo físico: {e}")

                # Elimina el registro de la imagen en la lista interna del sistema
                gestor.eliminar_imagen(id_del, diagnostico)
                print("Imagen eliminada del sistema.")
            else:
                # Si no se encontró el ID, lo informa al usuario
                print("ID no encontrado.")

        # Opción 5: Salir del sistema
        elif opcion == "5":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
