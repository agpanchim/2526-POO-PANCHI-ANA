# --------------------------------------------------
# Programa: Promedio semanal del clima
# Paradigma: Programación Tradicional
# Descripción:
#   Este programa solicita las temperaturas diarias
#   de una semana y calcula el promedio semanal
#   utilizando únicamente funciones.
# --------------------------------------------------

def ingresar_temperaturas():
    """
    Función que permite ingresar las temperaturas
    correspondientes a cada día de la semana.
    Retorna una lista con las temperaturas ingresadas.
    """
    temperaturas = []  # Lista para almacenar las temperaturas

    # Bucle para ingresar 7 temperaturas (una por cada día)
    for i in range(7):
        temp = float(input(f"Ingrese la temperatura del día {i+1}: "))
        temperaturas.append(temp)  # Se agrega la temperatura a la lista

    return temperaturas  # Retorna la lista completa


def calcular_promedio(temperaturas):
    """
    Función que calcula el promedio semanal
    a partir de una lista de temperaturas.
    """
    return sum(temperaturas) / len(temperaturas)


def main():
    """
    Función principal del programa.
    Coordina la ejecución de las demás funciones.
    """
    print("\n")
    print("=== Promedio semanal del clima (Programación Tradicional) ===")

    # Llamada a la función para ingresar datos
    temps = ingresar_temperaturas()

    # Cálculo del promedio semanal
    promedio = calcular_promedio(temps)

    # Muestra el resultado en pantalla
    print(f"El promedio semanal es: {promedio:.2f} °C")


# Llamada a la función principal
main()