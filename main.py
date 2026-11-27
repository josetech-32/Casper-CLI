import argparse
import json
import sys
from Casper import deteccion_tipo
from Casper import interoperabilidad
from Casper import metadatos
from Casper.reportes import guardar_reporte
from Casper.validaciones import validar_ruta_archivo


class FormatoAyudaEspanol(argparse.RawTextHelpFormatter):
    def _format_usage(self, usage, actions, groups, prefix):
        if prefix is None:
            prefix = "Uso: "
        return super()._format_usage(usage, actions, groups, prefix)

    def _split_lines(self, text, width):
        return text.splitlines()

"""---"""
def main():
    parser = argparse.ArgumentParser(
        prog="python main.py",
        description=(
            "==============================================================\n"
            "  CASPER CLI - Análisis de Archivos, Metadatos y Enumeración\n"
            "=============================================================="
        ),
        epilog=(
            "---------------------------------------------------------------\n"
            "Ejemplos de uso:\n\n"
            "  [Metadatos e información]\n"
            "    python main.py metadata --archivo imagen.jpg "
            "--output reporte.json --formato json\n"
            "    python main.py info --ruta documento.pdf "
            "--output info.json --formato json\n\n"
            "  [Detección y sistema]\n"
            "    python main.py tipo --archivo muestra.bin\n"
            "    python main.py enumerar --output enum.json "
            "--formato json\n"
            "---------------------------------------------------------------"
        ),
        formatter_class=FormatoAyudaEspanol,
        add_help=False,
    )
    """---"""
    parser._optionals.title = "Opciones generales"
    parser.add_argument(
        "-h",
        "--help",
        action="help",
        default=argparse.SUPPRESS,
        help="Muestra este mensaje de ayuda y sale",
    )

    subparsers = parser.add_subparsers(
        dest="comando",
        title="Comandos disponibles",
        metavar="COMANDO",
    )

    parser_meta = subparsers.add_parser(
        "metadata",
        help="Extraer metadatos de un archivo (imágenes o PDF)\n ",
        formatter_class=FormatoAyudaEspanol,
    )
    parser_meta.add_argument(
        "--archivo", required=True, help="Ruta del archivo a analizar"
    )
    parser_meta.add_argument("--output", help="Ruta para guardar el reporte")
    parser_meta.add_argument(
        "--formato",
        default="json",
        choices=["json", "txt"],
        help="Formato del reporte (por defecto: json)",
    )

    parser_info = subparsers.add_parser(
        "info",
        help="Obtener información básica del archivo\n ",
        formatter_class=FormatoAyudaEspanol,
    )
    parser_info.add_argument(
        "--ruta", required=True, help="Ruta del archivo"
    )
    parser_info.add_argument("--output", help="Ruta para guardar el reporte")
    parser_info.add_argument(
        "--formato",
        default="json",
        choices=["json", "txt"],
        help="Formato del reporte (por defecto: json)",
    )

    parser_tipo = subparsers.add_parser(
        "tipo",
        help="Detectar el tipo real de archivo mediante magic bytes\n ",
        formatter_class=FormatoAyudaEspanol,
    )
    parser_tipo.add_argument(
        "--archivo", required=True, help="Ruta del archivo a evaluar"
    )
    parser_tipo.add_argument("--output", help="Ruta para guardar el reporte")
    parser_tipo.add_argument(
        "--formato",
        default="json",
        choices=["json", "txt"],
        help="Formato del reporte (por defecto: json)",
    )

    parser_enum = subparsers.add_parser(
        "enumerar",
        help="Realizar enumeración defensiva del sistema operativo",
        formatter_class=FormatoAyudaEspanol,
    )
    parser_enum.add_argument(
        "--output", help="Ruta para guardar el reporte del sistema"
    )
    parser_enum.add_argument(
        "--formato",
        default="json",
        choices=["json", "txt"],
        help="Formato del reporte (por defecto: json)",
    )

    args = parser.parse_args()

    try:
        if args.comando == "metadata":
            validar_ruta_archivo(args.archivo)

            extension = args.archivo.lower().split('.')[-1]
            if extension in ["jpg", "jpeg", "png"]:
                resultado = metadatos.leer_exif_imagen(args.archivo)
            elif extension == "pdf":
                resultado = metadatos.leer_pdf(args.archivo)
            else:
                resultado = metadatos.info_archivo(args.archivo)

            if args.output:
                guardar_reporte(resultado, args.output, args.formato)
                print(
                    "¡Reporte generado y guardado exitosamente "
                    f"en '{args.output}'!"
                )
            else:
                print(resultado)

        elif args.comando == "info":
            validar_ruta_archivo(args.ruta)

            info_general = metadatos.info_archivo(args.ruta)
            errores = []
            if isinstance(info_general, dict) and "error" in info_general:
                errores.append(info_general["error"])

            resultado = {
                "archivo": args.ruta,
                "detalles_archivo": info_general
            }
            parametros = {
                "comando": "info",
                "ruta": args.ruta,
                "output": args.output,
                "formato": args.formato
            }

            if hasattr(args, 'output') and args.output:
                guardar_reporte(
                    resultado,
                    args.output,
                    args.formato,
                    parametros=parametros,
                    errores=errores,
                )
                print(
                    "¡Reporte generado y guardado exitosamente "
                    f"en '{args.output}'!"
                )
            else:
                print(json.dumps(
                    {
                        "parametros": parametros,
                        "resultados": resultado,
                        "errores": errores,
                    },
                    indent=4,
                    ensure_ascii=False,
                ))

        elif args.comando == "tipo":
            validar_ruta_archivo(args.archivo)

            resultado = deteccion_tipo.detectar_tipo_por_magia(
                args.archivo
            )

            if args.output:
                guardar_reporte(resultado, args.output, args.formato)
                print(
                    "¡Reporte generado y guardado exitosamente "
                    f"en '{args.output}'!"
                )
            else:
                print(resultado)

        elif args.comando == "enumerar":
            resultado = interoperabilidad.enumerar_sistema()

            if args.output:
                guardar_reporte(resultado, args.output, args.formato)
                print(
                    "¡Reporte de enumeración generado y guardado "
                    f"exitosamente en '{args.output}'!"
                )
            else:
                print(json.dumps(resultado, indent=4, ensure_ascii=False))

        else:
            parser.print_help()

    except Exception as e:
        print(f"Error en la ejecución: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
