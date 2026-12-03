"""
Enunciado:
Serialización y deserialización avanzada de clases en JSON mediante herencia
de json.JSONEncoder y json.JSONDecoder (PersonaEncoder y PersonaDecoder).

Autor: Blanca de Uña Martín
Curso: Python Agentic - Modulo 18_JSON
"""

import json


# Las clases no son serializables por defecto
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"Persona(nombre={self.nombre}, edad={self.edad})"


class PersonaEncoder(json.JSONEncoder):
    def default(self, objeto):
        if isinstance(objeto, Persona):
            return objeto.__dict__
        return super().default(objeto)


class PersonaDecoder(json.JSONDecoder):
    def __init__(self):
        super().__init__(object_hook=self.decode_persona)

    def decode_persona(self, diccionario):
        return Persona(diccionario["nombre"], diccionario["edad"])


persona = Persona("Juan", 27)
persona_json = json.dumps(persona, cls=PersonaEncoder)
print("JSON:", persona_json, type(persona_json))

new_persona = json.loads(persona_json, cls=PersonaDecoder)
print("Objeto reconstruido:", new_persona, type(new_persona))
