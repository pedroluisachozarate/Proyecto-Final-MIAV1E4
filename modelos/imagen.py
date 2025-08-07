"""
    Módulo que define la clase ImagenMedica para representar imágenes médicas.
    Incluye atributos como ID, nombre del archivo, ruta del archivo y diagnóstico.
    También implementa un método para devolver una representación legible de la imagen.
"""

# clase ImagenMedica que representa una imagen médica con sus atributos y métodos


class ImagenMedica:
    def __init__(self, id_imagen, nombre_archivo, ruta_archivo, diagnostico):
        self.id_imagen = id_imagen
        self.nombre_archivo = nombre_archivo
        self.ruta_archivo = ruta_archivo
        self.diagnostico = diagnostico

# devuelve una representación legible de la imagen, útil al imprimir en consola.
    def __str__(self):
        return (f"ID: {self.id_imagen} | Archivo: {self.nombre_archivo} | Diagnóstico: {self.diagnostico}")
