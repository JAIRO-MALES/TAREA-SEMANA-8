from MODELO.ANIMALES import Animal
from MODELO.PERRO import Perro

# Crear objetos
animal = Animal("Genérico")
perro = Perro("LOKY")

# Mostrar resultados
print(animal.sonido())
print(perro.sonido())