class Envase:
    def __init__(self, material, capacidad, forma, diseno, tapa, grabados):
        self.material = material
        self.capacidad = capacidad
        self.forma = forma
        self.diseno = diseno
        self.tapa = tapa
        self.grabados = grabados

    def contener_liquido(self):
        return "Conteniendo líquido"

    def transporte(self):
        return "Listo para transporte"

    def cierre_hermetico(self):
        return "Cierre hermético activado"

class BotellaPlastica(Envase):
    def __init__(self, material, capacidad, forma, diseno, tapa, grabados, transparente):
        super().__init__(material, capacidad, forma, diseno, tapa, grabados)
        self.transparente = transparente

    def compatibilidad(self):
        return "Bebidas frías"

    def manejo(self):
        return "Ligera y flexible"

class BotellaVidrio(Envase):
    def __init__(self, material, capacidad, forma, diseno, tapa, grabados, resistente_calor):
        super().__init__(material, capacidad, forma, diseno, tapa, grabados)
        self.resistente_calor = resistente_calor

    def compatibilidad(self):
        return "Bebidas frías y calientes"

    def manejo(self):
        return "Pesada, manejo cuidadoso"

class BaseDatosEnvases:
    def __init__(self):
        self.envases = []

    def agregar_envase(self, envase):
        self.envases.append(envase)

    def listar_envases(self):
        for envase in self.envases:
            print(envase.material, "-", envase.capacidad)

bd = BaseDatosEnvases()

b1 = BotellaPlastica("Plástico", "500ml", "Cilíndrica", "Simple", "Rosca", "Etiqueta", True)
b2 = BotellaVidrio("Vidrio", "750ml", "Alargada", "Elegante", "Corcho", "Grabado", True)

bd.agregar_envase(b1)
bd.agregar_envase(b2)

bd.listar_envases()