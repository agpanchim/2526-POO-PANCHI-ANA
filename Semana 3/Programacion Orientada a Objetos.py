# --------------------------------------------------
# Programa: Promedio semanal del clima
# Paradigma: Programación Orientada a Objetos (POO)
# Descripción:
#   Este programa calcula el promedio semanal del clima
#   utilizando una clase, aplicando encapsulamiento.
# --------------------------------------------------

class Clima:
    """
    Clase que representa la información diaria del clima.
    Aplica el concepto de encapsulamiento.
    """

    def __init__(self):
        """
        Constructor de la clase.
        Inicializa una lista privada para almacenar temperaturas.
        """
        self.__temperaturas = []  # Atributo privado

    def ingresar_temperaturas(self):
        """
        Método que permite ingresar las temperaturas
        correspondientes a cada día de la semana.
        """
        for i in range(7):
            temp = float(input(f"Ingrese la temperatura del día {i+1}: "))
            self.__temperaturas.append(temp)

    def calcular_promedio(self):
        """
        Método que calcula el promedio semanal
        de las temperaturas almacenadas.
        """
        return sum(self.__temperaturas) / len(self.__temperaturas)


def main():
    """
    Función principal del programa.
    Crea un objeto de la clase Clima y utiliza sus métodos.
    """
    print("=== Promedio semanal del clima (POO) ===")

    # Se crea el objeto de la clase Clima
    clima = Clima()

    # Se ingresan las temperaturas usando un método
    clima.ingresar_temperaturas()

    # Se calcula el promedio usando otro método
    promedio = clima.calcular_promedio()

    # Se muestra el resultado
    print(f"El promedio semanal es: {promedio:.2f} °C")


# Ejecución del programa
main()