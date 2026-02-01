# Función para ingresar las temperaturas diarias
def ingresar_temperaturas():
    temperaturas = []
    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura del día {dia}: "))
        temperaturas.append(temp)
    return temperaturas


# Función para calcular el promedio semanal
def promedio_semanal(temperaturas):
    return sum(temperaturas) / len(temperaturas)


# Programa principal
def main():
    temps = ingresar_temperaturas()
    promedio = promedio_semanal(temps)
    print(f"El promedio semanal de temperatura es: {promedio:.2f} °C")

main()