from .utils import comprobar_archivo


def validar_ruta_archivo(ruta: str) -> bool:
    """Valida que la ruta corresponda a un archivo existente."""
    if not comprobar_archivo(ruta):
        raise FileNotFoundError(
            f"Error: El archivo en la ruta '{ruta}' no existe o no es válido."
            )
    return True
