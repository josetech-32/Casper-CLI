"""
utils.py — Funciones compartidas para la librería Casper.
"""

import os


def comprobar_archivo(ruta: str) -> bool:
    """
    Verifica si una ruta es válida y el archivo existe.
    Evita repetir la validación de archivos en:
    metadatos.py y deteccion_tipo.py.
    """
    if not ruta or not isinstance(ruta, str):
        return False
    return os.path.isfile(ruta)


def generar_respuesta_error(mensaje: str) -> dict:
    """
    Estandariza los diccionarios de error
    para que ambos módulos respondan igual.
    """
    return {"error": mensaje}


def obtener_extension_archivo(ruta: str) -> str:
    """
    Extrae y limpia la extensión de un archivo de manera segura.
    """
    if not comprobar_archivo(ruta):
        return ""
    _, ext = os.path.splitext(ruta)
    return ext.lower().strip()
