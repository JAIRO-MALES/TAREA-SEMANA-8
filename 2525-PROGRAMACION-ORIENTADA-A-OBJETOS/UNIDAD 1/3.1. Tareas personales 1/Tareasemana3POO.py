class Clima:
    def __init__(self):
        self._temperaturas = [] # atributo encapsulado

    def ingresar_temperaturas(self):
     for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura del día {dia}: "))
        self._temperaturas.append(temp)


    def promedio_semanal(self):
        return sum(self._temperaturas) / len(self._temperaturas)
class ClimaSemanal(Clima):
    def mostrar_promedio(self):
     promedio = self.promedio_semanal()
     print(f"El promedio semanal de temperatura es: {promedio:.2f} °C")

clima = ClimaSemanal()
clima.ingresar_temperaturas()
clima.mostrar_promedio()