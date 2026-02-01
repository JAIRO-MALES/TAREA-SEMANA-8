class Persona:
    def __init__(self, nombre):
        """
        Constructor (__init__):
        Se ejecuta al crear el objeto.
        Inicializa el nombre de la persona.
        """
        self.nombre = nombre
        print(f"[INIT] Persona creada: {self.nombre}")

    def saludar(self):
        """Método simple"""
        print(f"Hola, mi nombre es {self.nombre}")

    def __del__(self):
        """
        Destructor (__del__):
        Se ejecuta cuando el objeto se elimina.
        Simula la limpieza del objeto.
        """
        print(f"[DEL] Persona eliminada: {self.nombre}")
