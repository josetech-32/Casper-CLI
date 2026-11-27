import json
from datetime import datetime


def guardar_reporte(
        datos, ruta_salida, formato="json", parametros=None, errores=None
        ):
    formato_limpio = (formato or "json").lower()
    if formato_limpio not in ("json", "txt"):
        raise ValueError(
            f"Formato no soportado: '{formato}'. Usa 'json' o 'txt'."
            )

    lista_errores = list(errores) if errores else []
    params_usados = parametros if parametros is not None else {}

    reporte = {
        "timestamp": datetime.now().isoformat(),
        "parametros": params_usados,
        "resultados": datos,
        "errores": lista_errores,
    }

    try:
        if formato_limpio == "json":
            with open(ruta_salida, "w", encoding="utf-8") as f:
                json.dump(reporte, f, indent=4, ensure_ascii=False)
        elif formato_limpio == "txt":
            with open(ruta_salida, "w", encoding="utf-8") as f:
                f.write(
                    f"TIMESTAMP: {reporte['timestamp']}\n"
                    )
                parametros_txt = json.dumps(
                    reporte["parametros"], ensure_ascii=False
                )
                f.write(f"PARAMETROS: {parametros_txt}\n")
                resultados_txt = json.dumps(
                    reporte["resultados"], ensure_ascii=False, indent=2
                )
                f.write(f"RESULTADOS: {resultados_txt}\n")
                errores_txt = json.dumps(
                    reporte["errores"], ensure_ascii=False
                )
                f.write(f"ERRORES: {errores_txt}\n")
    except OSError as e:
        raise RuntimeError(
            f"Error al guardar el reporte en '{ruta_salida}': {e}"
            ) from e
