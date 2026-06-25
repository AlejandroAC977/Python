from abc import ABC

class Animal(ABC):

    def __init__(self, nombre, edad):
        self._nombre = nombre      # protegido
        self.__edad = edad         # privado

    def get_edad(self):
        return self.__edad

    def set_edad(self, edad):
        if edad > 0:
            self.__edad = edad

    
class Perro(Animal):

    def hacer_sonido(self):
        return "Guau"

class Gato(Animal):

    def hacer_sonido(self):
        return "Miau"
    

compadre = Perro("compadre", 12)
animales = [Perro("Firulais", 3), Gato("Michi", 2)]

for animal in animales:
    print(f"{animal._nombre} dice {animal.hacer_sonido()}")

print("Compadre hace: "+compadre.hacer_sonido()+ " cuando ve algo")