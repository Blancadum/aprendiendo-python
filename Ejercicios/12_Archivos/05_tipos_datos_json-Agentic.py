"""
Enunciado:
Tipos de datos y sintaxis válida en JSON (JavaScript Object Notation):
- Objetos JSON: {"clave": valor}
- Arrays JSON: [...]
- Cadenas (siempre con comillas dobles), números, booleanos (true/false en minúsculas) y null.
Se muestran ejemplos válidos en JSON y se validan en Python con json.loads().

Autor: Blanca de Uña Martín
Curso: Python Agentic - Modulo 18_JSON
"""

import json

# 1. Objeto JSON {"propiedad": valor}
objeto_json = '{"nombre": "Anabel", "edad": 53}'
print("Objeto JSON:", json.loads(objeto_json))

# 2. Objeto JSON con una propiedad de tipo Array
objeto_con_array = '{"nombre": "Anabel", "edad": 53, "cursos": ["Python", "Java", "Angular"]}'
print("Objeto con array:", json.loads(objeto_con_array))

# 3. Array de objetos JSON (nota: en JSON los booleanos son true/false en minúsculas)
productos_json = """
[
    {"id": 1, "descripcion": "Pantalla", "precio": 129.95, "stock": true},
    {"id": 2, "descripcion": "Raton", "precio": 22.50, "stock": true},
    {"id": 3, "descripcion": "Teclado", "precio": 49.80, "stock": false}
]
"""
print("Array de objetos:", json.loads(productos_json))

# 4. Tipos numéricos en JSON (enteros decimales, reales y notación científica)
# Nota: JSON estándar solo admite números en base decimal (no 0x, 0o ni 0b).
numeros_json = '{"entero": 6, "real": 3.7865, "cientifica": 8.12233E13, "negativo": -39.564444E-12}'
print("Números JSON:", json.loads(numeros_json))

# 5. Booleanos en JSON: true y false
booleanos_json = '{"cansados": true, "ganas_fiesta": false}'
print("Booleanos JSON:", json.loads(booleanos_json))
