from dataclasses import dataclass

@dataclass
class Arista:
    origen: str
    destino: str
    coste: int
    tipo: str   # solo adyacente o transbordo


# todos los str sin acentos!!!

Aristas = [
    Arista(origen="Talleres", destino="San_Bernabe", coste=2, tipo="adyacente"),
    # 2 forma de hacer 
    Arista("San_Bernabe", "Talleres", 2, "adyacente") 
    #TODO: los aristas que queda :


]

