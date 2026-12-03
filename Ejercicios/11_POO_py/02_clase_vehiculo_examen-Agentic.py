"""
Enunciado:
Examen / Práctica de Programación Orientada a Objetos (POO):
Crear una clase 'Vehiculo' con constructor __init__(marca, modelo) y un método
mostrar_info() que imprima la marca y el modelo. Instanciar un coche y mostrar
su información.

Autor: Blanca de Uña Martín
Curso: Python Agentic - Modulo 14_POO
"""


class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_info(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}")


if __name__ == "__main__":
    coche = Vehiculo("Toyota", "Corolla")
    coche.mostrar_info()
