from servicios.servicio_persona import ServicioPersona

print("=== INICIO DEL PROGRAMA ===\n")

servicio = ServicioPersona()

servicio.crear_persona("Jairo")
servicio.crear_persona("Tania")

servicio.saludar_todos()

# Aquí se evidencia el uso de __del__
servicio.eliminar_personas()

print("\n=== GRACIAS ===")