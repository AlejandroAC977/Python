class carro():
    def __init__(self, modelo, marca):
        self._modelo = modelo
        self._marca = marca 

    def arrancar(self):
        return print("Hace ruido en", self._modelo)
    

nissan = carro(1998, "supra")

nissan.arrancar()