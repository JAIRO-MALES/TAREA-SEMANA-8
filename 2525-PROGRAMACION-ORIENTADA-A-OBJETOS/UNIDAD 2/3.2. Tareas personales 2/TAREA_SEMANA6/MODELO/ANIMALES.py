class Animal:
    def __init__(self, nombre):
        # Encapsulación: atributo privado
        self.__nombre = nombre

    # Metodo getter
    def get_nombre(self):
        return self.__nombre

    # Metodo que será sobrescrito (polimorfismo)
    def sonido(self):
        return "El animal hace un sonido"