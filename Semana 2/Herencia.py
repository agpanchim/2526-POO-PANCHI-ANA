# Universidad Estatal Amazonica
# Panchi Mallitasig Ana
# Técnicas de Programación: HERENCIA

# La herencia permite que una clase hija reutilice
# atributos y métodos de una clase padre.

# Ejemplo de Herencia: Sistema de Empleados
# En este ejemplo, la clase Empleado funciona como clase padre
# y contiene atributos básicos como el nombre y el salario.

class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    def mostrar_info(self):
        """Muestra la información básica del empleado."""
        print(f"Empleado: {self.nombre}, Salario: ${self.salario}")


# Clase hija que hereda de Empleado
class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario, horas):
        super().__init__(nombre, salario)  # Hereda nombre y salario
        self.horas = horas

    def mostrar_info(self):
        """Sobrescribe el método del padre para añadir más información."""
        print(f"[Tiempo Completo] {self.nombre} - ${self.salario}, Horas: {self.horas}")


# Clase hija diferente pero heredando lo mismo
class EmpleadoMedioTiempo(Empleado):
    def __init__(self, nombre, salario, dias):
        super().__init__(nombre, salario)
        self.dias = dias

    def mostrar_info(self):
        print(f"[Medio Tiempo] {self.nombre} - ${self.salario}, Días: {self.dias} por semana")


# Ejecución del ejemplo
emp1 = EmpleadoTiempoCompleto("Ana", 800, 40)
emp2 = EmpleadoMedioTiempo("Luis", 300, 3)

emp1.mostrar_info()
emp2.mostrar_info()
