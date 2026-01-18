# Sistema de Agencia de Vehículos

# Clase padre
class Vehiculo:
    def __init__(self, marca, modelo):
        # Atributos comunes a todos los vehículos
        self.marca = marca
        self.modelo = modelo

    def mostrar_descripcion(self):
        """
        Método que será sobrescrito por las clases hijas.
        Se define aquí para aplicar polimorfismo.
        """
        pass


# Clase hija Auto
class Auto(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        # Llama al constructor de la clase padre
        super().__init__(marca, modelo)
        self.puertas = puertas

    def mostrar_descripcion(self):
        # Implementación específica para autos
        return f"Auto | Marca: {self.marca}, Modelo: {self.modelo}, Puertas: {self.puertas}"


# Clase hija Motocicleta
class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, cilindrada):
        # Llama al constructor de la clase padre
        super().__init__(marca, modelo)
        self.cilindrada = cilindrada

    def mostrar_descripcion(self):
        # Implementación específica para motocicletas
        return f"Motocicleta | Marca: {self.marca}, Modelo: {self.modelo}, Cilindraje: {self.cilindrada} cc"


# =====================================================
# Programa principal
# =====================================================

# Lista de vehículos (simula el inventario de la agencia)
vehiculos = [
    Auto("Toyota", "Corolla", 4),
    Auto("Chevrolet", "Spark", 5),
    Motocicleta("Yamaha", "FZ", 150),
    Motocicleta("Honda", "CBR", 250)
]

# Recorremos la lista aplicando polimorfismo
print("Inventario de la Agencia de Vehículos:\n")

for vehiculo in vehiculos:
    # Cada objeto responde según su tipo,
    # aunque todos se tratan como Vehiculo
    print(vehiculo.mostrar_descripcion())
