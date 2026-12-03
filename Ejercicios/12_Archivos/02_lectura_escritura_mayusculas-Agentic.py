"""
Enunciado:
Abrir fichero.txt en modo lectura, leer su contenido, pasarlo a mayúsculas
y copiarlo en fichero2.txt (modo "w+t"). Al finalizar, leer el contenido de fichero2.txt.

Autor: Blanca de Uña Martín
Curso: Python Agentic - Modulo 15_Ficheros_Texto
"""

try:
    with open("fichero.txt", "rt", encoding="utf-8") as fichero1:
        texto_mayusculas = fichero1.read().upper()

    with open("fichero2.txt", "w+t", encoding="utf-8") as fichero2:
        fichero2.write(texto_mayusculas)
        fichero2.seek(0)
        print("--- CONTENIDO DE FICHERO2.TXT ---")
        print(fichero2.read())
except Exception as error:
    print("Error en el manejo de ficheros:", error)
