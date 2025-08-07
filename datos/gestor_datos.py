import os
from modelos.imagen import ImagenMedica


class GestorImagenes:
    """
    Gestiona imágenes médicas: agregar, eliminar, modificar, listar y cargar.
    Las imágenes se agrupan por diagnóstico (COVID, Normal, etc).
    """

    def __init__(self):
        # Diccionario con listas de imágenes por diagnóstico
        self.imagenes_por_carpeta = {
            "COVID": [],
            "Normal": [],
            "Viral Pneumonia": [],
            "Lung Opacity": []
        }
        self.contador_id = 1  # ID único para cada imagen

    def agregar_imagen(self, nombre_archivo, ruta_archivo, diagnostico):
        """Agrega una imagen con ID único a la lista del diagnóstico."""
        imagen = ImagenMedica(
            id_imagen=self.contador_id,
            nombre_archivo=nombre_archivo,
            ruta_archivo=ruta_archivo,
            diagnostico=diagnostico
        )
        self.imagenes_por_carpeta[diagnostico].append(imagen)
        self.contador_id += 1
        return imagen

    def eliminar_imagen(self, id_imagen, diagnostico):
        """Elimina la imagen con el ID dado de la lista del diagnóstico. Devuelve True si se elimina, False si no."""
        lista = self.imagenes_por_carpeta.get(diagnostico, [])
        for img in lista:
            if img.id_imagen == id_imagen:
                lista.remove(img)
                return True
        return False

    def listar_imagenes(self, diagnostico):
        """Devuelve la lista de imágenes del diagnóstico."""
        return self.imagenes_por_carpeta.get(diagnostico, [])

    def modificar_imagen(self, id_imagen, diagnostico, nuevo_nombre=None, nueva_ruta=None, nuevo_diagnostico=None):
        """
        Cambia nombre, ruta o diagnóstico de la imagen con ese ID.
        Si cambia de diagnóstico, mueve la imagen a la nueva lista.
        """
        lista = self.imagenes_por_carpeta.get(diagnostico, [])
        for img in lista:
            if img.id_imagen == id_imagen:
                if nuevo_nombre:
                    img.nombre_archivo = nuevo_nombre
                if nueva_ruta:
                    img.ruta_archivo = nueva_ruta
                if nuevo_diagnostico and nuevo_diagnostico in self.imagenes_por_carpeta:
                    lista.remove(img)
                    img.diagnostico = nuevo_diagnostico
                    self.imagenes_por_carpeta[nuevo_diagnostico].append(img)
                return True
        return False

    def cargar_imagenes_de_carpeta(self, carpeta, diagnostico):
        """
        Carga todos los archivos de una carpeta y los agrega a la lista del diagnóstico.
        Si la carpeta no existe o está vacía, lo indica por pantalla.
        """
        if not os.path.exists(carpeta):
            print(f"Carpeta no encontrada: {carpeta}")
            return

        imagenes = os.listdir(carpeta)
        if not imagenes:
            print(f"No hay imágenes en la carpeta: {carpeta}")
            return

        for nombre_archivo in imagenes:
            ruta_archivo = os.path.join(carpeta, nombre_archivo)
            self.agregar_imagen(nombre_archivo, ruta_archivo, diagnostico)

        print(f"{len(imagenes)} imágenes cargadas de {diagnostico}")
