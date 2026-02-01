from MODELO.ANIMALES import Animal

class Perro(Animal):
    def __init__(self, nombre):
        super().__init__(nombre)

    # Polimorfismo: metodo sobrescrito
    def sonido(self):
        return f"El perro {self.get_nombre()} dice: Guau"