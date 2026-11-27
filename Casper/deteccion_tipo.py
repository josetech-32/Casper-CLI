"""
deteccion_tipo.py — Módulo para detección
de tipos de archivos mediante firmas.
Forma parte de la librería Casper.
Autores: José Serrano
"""

from .utils import comprobar_archivo, obtener_extension_archivo


def obtener_firma_bytes(
    ruta_archivo: str, num_bytes: int = 4
) -> bytes:
    """
    Lee los primeros bytes (magic numbers).

    Args:
        ruta_archivo (str): Ruta al archivo.
        num_bytes (int, optional): Bytes.

    Returns:
        bytes: Bytes leídos en binario.
    """
    if not comprobar_archivo(ruta_archivo):
        print("[ERROR] El archivo no existe o no es accesible.")
        return b""

    try:
        with open(ruta_archivo, "rb") as f:
            return f.read(num_bytes)
    except PermissionError:
        print("[ERROR] Sin permisos.")
        return b""
    except Exception as e:
        print(f"[ERROR] {type(e).__name__}")
        return b""


def detectar_tipo_por_magia(
    ruta_archivo: str
) -> str:
    """
    Identifica el tipo real de un archivo.

    Args:
        ruta_archivo (str): Ruta al archivo.

    Returns:
        str: Tipo de archivo detectado.
    """
    if not comprobar_archivo(ruta_archivo):
        return "No encontrado"

    try:
        firma = obtener_firma_bytes(
            ruta_archivo, 4
        )

        if not firma:
            return "Vacío"

        if firma.startswith(b"\x89PNG"):
            return "Imagen PNG"
        elif firma.startswith(
            b"\xff\xd8\xff"
        ):
            return "Imagen JPEG"
        elif firma.startswith(b"%PDF"):
            return "Documento PDF"
        elif firma.startswith(
            b"PK\x03\x04"
        ):
            return "Archivo ZIP / Office"
        else:
            return "Desconocido"
    except Exception as e:
        print(f"[ERROR] {type(e).__name__}")
        return "Error"


def validar_coincidencia(
    ruta_archivo: str
) -> bool:
    """
    Verifica si la extensión coincide.

    Args:
        ruta_archivo (str): Ruta a validar.

    Returns:
        bool: True si coincide o False.
    """
    if not comprobar_archivo(ruta_archivo):
        return False

    ext = obtener_extension_archivo(ruta_archivo)
    tipo = detectar_tipo_por_magia(
        ruta_archivo
    )

    if "PNG" in tipo and ext != ".png":
        return False
    if "PDF" in tipo and ext != ".pdf":
        return False

    return True
