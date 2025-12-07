# Universidad Estatal Amazonica
# Panchi Mallitasig Ana
# Técnicas de Programación: ABSTRACCIÓN

# La abstracción permite crear clases que representan
# SOLO lo esencial de un objeto.

# EJEMPLO: En este ejemplo, el usuario solo interactúa con dos acciones principales:
# llenar la cafetera y preparar café, sin conocer cómo funcionan internamente sus variables.

class Cafetera:
    def __init__(self):
        # Detalles internos
        self.agua = 0
        self.cafe = 0

    def llenar(self):
        """Método esencial: llenar la cafetera"""
        self.agua = 100
        self.cafe = 100
        print("Cafetera lista para preparar café.")

    def preparar_cafe(self):
        """Oculta la complejidad interna y solo muestra la acción principal"""
        if self.agua > 0 and self.cafe > 0:
            print("Preparando café...")
        else:
            print("No hay suficiente agua o café.")

# EJECUCIÓN (esto hace que imprima)

caf = Cafetera()     # Crear el objeto
caf.llenar()         # Llamar método
caf.preparar_cafe()  # Llamar método
