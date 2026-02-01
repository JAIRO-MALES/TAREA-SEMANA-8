def ingresar_temperaturas():     # Funcion para ingresar temperaturas diarias
    temperaturas = []
    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura {dia}: "))
        temperaturas.append(temp)
    return temperaturas

def promedio_semanal(temperaturas):   # Funcion que nos ayudara a calcular el promedio
    return sum(temperaturas) / len(temperaturas)


# Programa Principal
def main():
    temps = ingresar_temperaturas()
    promedio = promedio_semanal(temps)
    print(f"El promedio de temperatura semanal es: {promedio:.2f} °C")

main()