from modelos.persona import Persona

class ServicioPersona:
    def __init__(self):
        """
        Inicializa una lista de personas.
        """
        self.personas = []
        print("[INIT] Servicio de personas iniciado")

    def crear_persona(self, nombre):
        """Crea una persona y la guarda"""
        persona = Persona(nombre)
        self.personas.append(persona)

    def saludar_todos(self):
        """Hace que todas las personas saluden"""
        for persona in self.personas:
            persona.saludar()

    def eliminar_personas(self):
        """
        Elimina todas las personas.
        Al hacerlo, se ejecutan los destructores.
        """
        print("[SERVICIO] Eliminando personas...")
        self.personas.clear()
