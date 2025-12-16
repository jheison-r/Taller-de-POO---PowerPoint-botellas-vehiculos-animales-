class Animal:
    def __init__(self, nombre, edad, habitat, dieta, tamano, color):
        self.nombre = nombre
        self.edad = edad
        self.habitat = habitat
        self.dieta = dieta
        self.tamano = tamano
        self.color = color

    def moverse(self):
        return "El animal se mueve"

    def alimentarse(self):
        return "El animal se alimenta"

    def dormir(self):
        return "El animal duerme"
class Caballo(Animal):
    def moverse(self):
        return "El caballo galopa"

    def comunicacion(self):
        return "Relincha"
class Cocodrilo(Animal):
    def moverse(self):
        return "Nada y se arrastra"

    def adaptacion(self):
        return "Alta resistencia"
    
    class BaseDatosAnimales:
    def __init__(self):
        self.animales = []

    def agregar(self, animal):
        self.animales.append(animal)

    def mostrar(self):
        for a in self.animales:
            print(a.nombre, "-", a.habitat)
            

"zona de codigo principal"

bd_animales = BaseDatosAnimales()

caballo = Caballo("Spirit", 5, "Pradera", "Herbívoro", "Grande", "Marrón")
coco = Cocodrilo("Rex", 12, "Ríos", "Carnívoro", "Grande", "Verde")
pez = Pez("Nemo", 1, "Océano", "Omnívoro", "Pequeño", "Naranja")

bd_animales.agregar(caballo)
bd_animales.agregar(coco)
bd_animales.agregar(pez)

bd_animales.mostrar()

