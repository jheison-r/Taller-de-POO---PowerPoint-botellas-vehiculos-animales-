class Vehiculo:
    def __init__(self, modelo, color, motor, puertas, capacidad, combustible):
        self.modelo = modelo
        self.color = color
        self.motor = motor
        self.puertas = puertas
        self.capacidad = capacidad
        self.combustible = combustible
        self.encendido = False

    def arrancar(self):
        self.encendido = True
        return "El vehículo ha arrancado"

    def apagar(self):
        self.encendido = False
        return "El vehículo se ha apagado"

    def acelerar(self):
        return "El vehículo está acelerando"

    def frenar(self):
        return "El vehículo está frenando"

    def luces(self, estado):
        return f"Luces {estado}"



class Auto(Vehiculo):
    def __init__(self, modelo, color, motor, puertas, capacidad, combustible, deportivo):
        super().__init__(modelo, color, motor, puertas, capacidad, combustible)
        self.deportivo = deportivo

    def tipo_auto(self):
        if self.deportivo:
            return "Es un auto deportivo"
        else:
            return "Es un auto familiar"



class Camioneta(Vehiculo):
    def __init__(self, modelo, color, motor, puertas, capacidad, combustible, carga_maxima):
        super().__init__(modelo, color, motor, puertas, capacidad, combustible)
        self.carga_maxima = carga_maxima

    def capacidad_carga(self):
        return f"Capacidad de carga: {self.carga_maxima} kg"

class BDVehiculos:
    def __init__(self):
        self.vehiculos = []

    def crear(self, vehiculo):
        self.vehiculos.append(vehiculo)

    def listar(self):
        for i, v in enumerate(self.vehiculos):
            print(i, v.modelo, "-", v.color)

    def actualizar(self, index, color):
        self.vehiculos[index].color = color

    def eliminar(self, index):
        self.vehiculos.pop(index)

auto1 = Auto("BMW Z4", "Negro", "2.0 Turbo", 2, 2, "Gasolina", True)
camioneta1 = Camioneta("Hyundai H1", "Blanco", "2.5 Diesel", 4, 12, "Diesel", 1200)


base_datos_vehiculos.append(auto1)
base_datos_vehiculos.append(camioneta1)


print(auto1.arrancar())
print(auto1.acelerar())
print(auto1.tipo_auto())

print(camioneta1.arrancar())
print(camioneta1.capacidad_carga())
print(camioneta1.apagar())