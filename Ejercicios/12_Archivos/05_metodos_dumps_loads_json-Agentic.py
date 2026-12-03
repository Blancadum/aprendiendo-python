"""
Enunciado:
Serialización y deserialización en JSON con los métodos dumps() y loads():
- json.dumps(): convierte tipos de Python (bool, None, list, dict) a cadena JSON.
- json.loads(): convierte una cadena JSON a tipos nativos de Python.
- Uso de object_hook para reconstruir objetos personalizados (clase Persona).

Autor: Blanca de Uña Martín
Curso: Python Agentic - Modulo 18_JSON
"""

import json

# dumps() -> traduce los datos de Python en JSON
cansado = True
print(json.dumps(cansado))  # true

# Probar a traducir None, ['a','b','c']
print(json.dumps(None))  # null
print(json.dumps(["a", "b", "c"]))  # ["a", "b", "c"]

# loads() -> coge un string de JSON y lo transforma en dato Python
texto_n = "1234.56"
print(json.loads(texto_n), type(json.loads(texto_n)))

texto = '"Esto es una prueba"'
print(json.loads(texto), type(json.loads(texto)))

lista = '[1, 2.5, true, null, ["a", "b", "c"]]'
print(json.loads(lista), type(json.loads(lista)))

objeto = '{"nombre": "Anabel", "edad": 53, "cursos": ["Python", "Java", "Angular"]}'
print(json.loads(objeto), type(json.loads(objeto)))


# Las clases no son serializables por defecto
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    @staticmethod
    def encode(objeto):
        if isinstance(objeto, Persona):
            return objeto.__dict__
        raise TypeError("No es instancia de Persona")

    @staticmethod
    def decode(objeto):
        print("Diccionario decodificado:", objeto)
        return Persona(objeto["nombre"], objeto["edad"])

    def __str__(self):
        return f"Nombre: {self.nombre}, Edad: {self.edad}"


persona = Persona("Juan", 27)
persona_json = json.dumps(persona, default=Persona.encode)
print("Persona serializada:", persona_json)

persona_recuperada = json.loads(persona_json, object_hook=Persona.decode)
print("Persona recuperada:", persona_recuperada)
