"""
Lectura y Procesamiento de Documentos XML en Python:
- Módulo estándar: xml.etree.ElementTree
- xmlet.parse(): procesa el archivo XML y devuelve el árbol.
- getroot(): obtiene el elemento raíz (<empleados>).
- findall('empleado'): busca y devuelve todos los nodos hijos coincidentes.
- Propiedades de un elemento XML:
    * elemento.tag: nombre de la etiqueta XML (ej. 'nombre', 'sueldo').
    * elemento.text: texto contenido dentro de la etiqueta.
    * elemento.attrib: diccionario con los atributos de la etiqueta (ej. {'moneda': 'euros'}).

Autor: Blanca de Uña Martín
Curso: Python Agentic - Modulo 17_XML
"""

import xml.etree.ElementTree as xmlet

# Elegir el documento .xml que vamos a procesar
empleados = xmlet.parse("empleados.xml")

# Nos posicionamos en la raíz del documento
root = empleados.getroot()

# Mostrar la etiqueta raíz
print("Etiqueta raíz:", root.tag)  # empleados
print("-" * 40)

# Recorrer los empleados que tenemos en el documento xml
for empl in empleados.findall("empleado"):
    print("Elemento:", empl.tag)
    for propiedad in empl:
        if propiedad.tag == "sueldo":
            print(f"  {propiedad.tag} : {propiedad.text} {propiedad.attrib['moneda']}")
        else:
            print(f"  {propiedad.tag} : {propiedad.text}")
    print("-" * 40)
