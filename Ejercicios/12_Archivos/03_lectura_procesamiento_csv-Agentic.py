"""
Ejercicio Práctico: Lectura y Procesamiento de Fichero CSV (empleados.csv)

Objetivos:
1. Leer el fichero 'empleados.csv' usando la librería estándar 'csv'.
2. Saltar la cabecera (primera fila) con next().
3. Mostrar cada empleado con formato amigable.
4. Calcular el sueldo total y el sueldo medio de la plantilla.
5. Filtrar empleados con sueldo superior a 50.000 €.
6. Demostrar la alternativa con csv.DictReader (acceso por nombre de columna).

Autor: Blanca de Uña Martín
Curso: Python Agentic - Modulo 16_CSV
"""

import csv

print("=" * 55)
print("  PARTE 1: LECTURA BÁSICA CON csv.reader()")
print("=" * 55)

# Modo estándar de apertura con 'newline=""'
with open("empleados.csv", newline="", encoding="utf-8") as empleadoscsv:
    datos = csv.reader(empleadoscsv, delimiter=",")

    # next(datos) extrae la primera fila (la cabecera) para no tratarla como datos
    cabecera = next(datos)
    print("Cabecera del CSV:", cabecera)
    print("-" * 55)

    total_sueldos = 0
    contador_empleados = 0

    print("Listado de empleados:")
    for fila in datos:
        # fila es una lista: ['1', 'Juan', 'Lopez', 'juan@gmail.com', '47000']
        emp_id = fila[0]
        nombre = fila[1]
        apellido = fila[2]
        email = fila[3]
        sueldo = float(fila[4])

        total_sueldos += sueldo
        contador_empleados += 1

        print(f"  • ID {emp_id}: {nombre} {apellido:<10} | Email: {email:<20} | Sueldo: {sueldo:.2f} €")

    # Cálculos estadísticos
    sueldo_medio = total_sueldos / contador_empleados if contador_empleados > 0 else 0
    print("-" * 55)
    print(f"Total empleados : {contador_empleados}")
    print(f"Gasto en sueldos: {total_sueldos:.2f} €")
    print(f"Sueldo medio    : {sueldo_medio:.2f} €")


print("\n" + "=" * 55)
print("  PARTE 2: FILTRADO CON csv.DictReader()")
print("=" * 55)

# DictReader lee cada fila como un diccionario usando la cabecera como claves
with open("empleados.csv", newline="", encoding="utf-8") as empleadoscsv:
    lector_dict = csv.DictReader(empleadoscsv, delimiter=",")

    print("Empleados con sueldo > 50.000 €:")
    for empleado in lector_dict:
        sueldo = float(empleado["Sueldo"])
        if sueldo > 50000:
            print(f"  ⭐ {empleado['Nombre']} {empleado['Apellido']} gana {sueldo:.2f} €")
