"""
Enunciado:
Lectura de ficheros de texto en Python:
- Apertura en modo lectura texto ("rt").
- read(): lee todo el contenido como cadena (str).
- splitlines(): divide el texto en una lista de líneas sin saltos de línea.
- seek(0): devuelve el puntero al inicio del fichero.
- readlines(): lee todas las líneas directamente en una lista.

Autor: Blanca de Uña Martín
Curso: Python Agentic - Modulo 15_Ficheros_Texto
"""

try:
    fichero = open("fichero.txt", "rt", encoding="utf-8")

    # 1.- Leer todo el contenido del fichero
    texto = fichero.read()
    print(texto)  # texto es de tipo str

    lineas = texto.splitlines()
    print(lineas)  # lineas es una lista

    # Mover el cursor al inicio
    fichero.seek(0)
    lineas = fichero.readlines()
    print(lineas)  # lineas es una lista

    fichero.close()
except FileNotFoundError:
    print("No se pudo abrir el fichero")
