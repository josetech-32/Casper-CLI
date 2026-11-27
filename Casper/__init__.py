"""Casper — Análisis de archivos."""

__version__ = "0.1.0"
__author__ = "Equipo Casper"
__all__ = [
    "leer_exif_imagen",
    "leer_pdf",
    "info_archivo",
]

from .metadatos import leer_exif_imagen, leer_pdf, info_archivo
