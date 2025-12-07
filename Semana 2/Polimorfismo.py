# Universidad Estatal Amazonica
# Panchi Mallitasig Ana
# Técnicas de Programación: POLIMORFISMO

# El polimorfismo permite que el mismo método tenga
# distintas implementaciones según el tipo de objeto.
#
# Ejemplo de Polimorfismo: Calculadora de operaciones
# Todas las clases tienen un método,
# pero cada una realiza la operación distinta según el objeto.

class Operacion:
    def calcular(self, a, b):
        print("Resultado genérico:", a + b)

class Suma(Operacion):
    def calcular(self, a, b):
        print("Suma:", a + b)

class Resta(Operacion):
    def calcular(self, a, b):
        print("Resta:", a - b)

class Multiplicacion(Operacion):
    def calcular(self, a, b):
        print("Multiplicación:", a * b)

# Lista de operaciones
operaciones = [Suma(), Resta(), Multiplicacion()]

# Se llama al mismo método en diferentes objetos
for op in operaciones:
    op.calcular(8, 5)

