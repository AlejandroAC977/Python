class Persona:  # class crea la clase

    def __init__(self, nombre, edad): # init es el contructor 
        self._nombre = nombre         # self representa la instancia actual del objeto
        self.__edad = edad            # atributos, __ y _ son privado y protegido

    def saludar(self):                # esto es un metodo, siempre llevan SELF como primer parametro
        return f"Hola, soy {self.nombre} y tengo {self.edad} años"
    

persona1 = Persona("Juan", 25) #creaciond eun objeto y uso de uno de sus metodos 

print(persona1.saludar())