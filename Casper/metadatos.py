"""
metadatos.py — Módulo de extracción de metadatos de archivos y documentos.
Forma parte de la librería Casper.
Autor: Diego López Moreno
"""

import os
from PIL import Image
from PIL import ExifTags
import PyPDF2
from .utils import (
    comprobar_archivo, generar_respuesta_error, obtener_extension_archivo,
)


def leer_exif_imagen(ruta):
    """Función para sacar los datos EXIF de una imagen.

    Args:
        ruta (str): Ruta del archivo de imagen.

    Returns:
        dict: Diccionario con los datos encontrados.
    """
    if not comprobar_archivo(ruta):
        return generar_respuesta_error(
            "El archivo no existe o la ruta no es válida"
            )

    try:
        img = Image.open(ruta)
        info_exif = img._getexif()
        datos = {
            "formato": img.format,
            "tamano": img.size,
            "exif": {}
        }

        if info_exif:
            for tag_id, valor in info_exif.items():
                tag = ExifTags.TAGS.get(tag_id, tag_id)
                datos["exif"][str(tag)] = str(valor)
        return datos

    except Exception as e:
        return generar_respuesta_error(str(e))


def leer_pdf(ruta):
    """Función para ver el autor y las páginas de un PDF.

    Args:
        ruta (str): Ruta del archivo PDF.

    Returns:
        dict: Diccionario con la info básica del PDF.
    """
    if not comprobar_archivo(ruta):
        return generar_respuesta_error(
            "El archivo PDF no existe o la ruta no es válida"
            )

    if obtener_extension_archivo(ruta) != ".pdf":
        return generar_respuesta_error(
            "El archivo seleccionado no es un PDF válido"
            )

    try:
        archivo = open(ruta, "rb")
        lector = PyPDF2.PdfReader(archivo)
        meta = lector.metadata

        resultado = {
            "paginas": len(lector.pages),
            "autor": meta.author if meta and meta.author else "Desconocido",
            "titulo": meta.title if meta and meta.title else "Desconocido"
        }
        archivo.close()
        return resultado

    except Exception as e:
        return generar_respuesta_error(str(e))


def info_archivo(ruta):
    """Saca el tamaño en bytes y la ruta absoluta de cualquier archivo.

    Args:
        ruta (str): Ruta del archivo.

    Returns:
        dict: Diccionario con tamaño y ruta.
    """
    if not comprobar_archivo(ruta):
        return generar_respuesta_error(
            "El archivo no existe o la ruta no es válida"
            )

    try:
        tamanio = os.path.getsize(ruta)
        return {
            "ruta": os.path.abspath(ruta),
            "bytes": tamanio
        }

    except Exception as e:
        return generar_respuesta_error(str(e))
