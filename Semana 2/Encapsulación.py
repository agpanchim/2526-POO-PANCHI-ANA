# Universidad Estatal Amazonica
# Panchi Mallitasig Ana
# Técnicas de Programación: ENCAPSULACIÓN

# La encapsulación protege los datos internos de una
# clase para evitar que se modifiquen de forma directa.

# Ejemplo de Encapsulamiento: Control de Temperatura de un Horno
# El atributo temperatura está encapsulado, ya que el usuario no puede modificar la temperatura directamente


class Horno:
    def __init__(self):
        # Temperatura protegida con encapsulamiento
        self.__temperatura = 0

    def encender(self):
        """Enciende el horno en una temperatura segura."""
        self.__temperatura = 180
        print("Horno encendido a 180°C.")

    def ajustar_temperatura(self, nueva_temp):
        """
        Solo permite ajustar la temperatura si está en un rango seguro.
        Esto evita que el usuario establezca valores peligrosos.
        """
        if 50 <= nueva_temp <= 250:
            self.__temperatura = nueva_temp
            print(f"Temperatura ajustada a {nueva_temp}°C.")
        else:
            print("Error: Temperatura fuera del rango permitido (50–250°C).")

    def obtener_temperatura(self):
        """Retorna la temperatura actual de forma controlada."""
        return self.__temperatura

# Ejecución
horno = Horno()
horno.encender()
horno.ajustar_temperatura(200)
horno.ajustar_temperatura(500)  # No permitido
print("Temperatura actual:", horno.obtener_temperatura(), "°C")
