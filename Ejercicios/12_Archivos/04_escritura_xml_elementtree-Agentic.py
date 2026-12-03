"""
Enunciado:
Escritura y modificación de documentos XML en Python con xml.etree.ElementTree:
- Parsear un XML existente (empleados.xml).
- Crear un nuevo elemento <empleado> y sus subelementos (<id>, <nombre>, <email>, <dpto>, <sueldo>).
- Añadir atributos a una etiqueta (<sueldo moneda="libras">).
- Guardar el árbol resultante en un nuevo archivo XML (empleados_2.xml).

Autor: Blanca de Uña Martín
Curso: Python Agentic - Modulo 17_XML
"""

import xml.etree.ElementTree as xmlet

# Elegir el documento .xml que vamos a procesar
empleados = xmlet.parse("empleados.xml")

# Nos posicionamos en la raíz del documento
root = empleados.getroot()

# Crear un nuevo empleado
nuevo_empleado = xmlet.Element("empleado")

# Crear las propiedades o subelementos de empleado
xmlet.SubElement(nuevo_empleado, "id").text = "00134"
xmlet.SubElement(nuevo_empleado, "nombre").text = "Pepito Perez"
xmlet.SubElement(nuevo_empleado, "email").text = "pepito@gmail.com"
xmlet.SubElement(nuevo_empleado, "dpto").text = "Contabilidad"
xmlet.SubElement(nuevo_empleado, "sueldo", {"moneda": "libras"}).text = "53000"

# Agregamos el nuevo empleado al root
root.append(nuevo_empleado)

# Escribimos el archivo
empleados.write("empleados_2.xml", encoding="utf-8", xml_declaration=True)
print("Archivo 'empleados_2.xml' generado correctamente.")
