from abc import ABC, abstractmethod

class Animal(ABC):  # Clase abstracta
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def hacer_sonido(self):   #obliga a las clases hijas a implementar estos metodos
        pass


class Perro(Animal):

    def hacer_sonido(self):
        return "Guau"
    
perro = Perro("juancho")
print(f"{perro.nombre} dice {perro.hacer_sonido()}")