# Librería Casper

# PIA_PC

## ***Grupo: 061***

## Repositorio dedicado a la creación del PIA de Programación para ciberseguridad

**Docente:** Perla Marlen Viera Gónzalez 

| Integrante | Matrícula | Carrera |
| :--- | :--- | :--- |
| Diego López Moreno | 2142590 | LSTI |
| José de Jesús Moreno Salazar| 2181384 | LSTI |
| Juan José Serrano Gutierrez | 2216199 | LSTI |
| Rubén Alejandro Álvarez Arcivar | 2194307 | LSTI |

# Paquete temático que se usará: **'Paquete E Análisis de archivos'**

| Módulo | Descripción | Funciones principales |
| :--- | :--- | :--- |
| `metadatos.py` | Extracción de datos EXIF de imágenes, información básica de PDF y tamaño/ruta de archivos | `leer_exif_imagen()`, `leer_pdf()`, `info_archivo()` |
| `deteccion_tipo.py` | Lectura de firmas de bytes (*magic numbers*), detección de tipo real y validación de extensión | `obtener_firma_bytes()`, `detectar_tipo_por_magia()`, `validar_coincidencia()` |
| `interoperabilidad.py` | Enumeración defensiva del sistema operativo, red, procesos, servicios y usuarios | `detectar_os()`, `ejecutar_comando()`, `enumerar_sistema()` |

# Casper analiza archivos y documentos para extraer metadatos, detectar su tipo real mediante firmas de bytes y realizar enumeración defensiva del sistema.

# Instalación y Verificación

1. Clona el repositorio en tu equipo local:
   ```bash
   git clone [https://github.com/Diego5-7/Casper.git](https://github.com/Diego5-7/Casper.git)
   cd Casper
2.- Instala las dependecias necesarias:

     pip install -r requirements.txt
3.- Verificar que los módulos principales se importen correctamente sin errores ejecutando: 
  ```
  python -c "import metadatos; import deteccion_tipo; import strings_extractor; import Interoperabilidad; print('¡Módulos importados correctamente!')"
```
4.- Manual de Uso (CLI)

La herramienta cuenta con una interfaz de comandos (`argparse`). Para ver la ayuda general y comprobar los comandos disponibles, ejecuta:
```
python main.py --help
```
## **Comandos Principales**

a. Extraer metadatos de un archivo (Imagen o PDF) con salida a JSON:
```
python main.py metadata --archivo ruta/al/archivo.jpg --output test.json --formato json
```
b.- Obtener información básica del archivo:
```
python main.py info --ruta ruta/al/archivo.pdf --output test.json --formato json
```
c. Detectar el tipo real de archivo (`tipo`)
Permite identificar el tipo real de un archivo evaluando su contenido y estructura, útil para verificar si la extensión coincide con su formato interno.

```bash
python main.py tipo --archivo ruta/al/archivo.ext
```
d. Realizar enumeración defensiva del sistema (`enumerar`)
Ejecuta la enumeración defensiva del sistema adaptándose de forma nativa al sistema operativo (PowerShell en Windows o Bash en Linux/macOS) para recopilar información clave del equipo.

```bash
python main.py enumerar --output enum.json --formato json
```
# Autores
José de Jesús Moreno Salazar (@JoseMoreno58)

Juan José Serrano Gutierrez (@josetech-32)

Rubén Alejandro Álvarez Arciva (@Ruben1616)

Diego Lopez Moreno (@Diego5-7)

## Licencia

MIT
