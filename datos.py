from dataclasses import dataclass

@dataclass
class Arista:
    origen: str
    destino: str
    coste: float
    tipo: str   # solo adyacente o transbordo


# todos los str sin acentos!!!

Aristas = [
    Arista(origen="Talleres", destino="San Bernabe", coste=1.0, tipo="adyacente"),
    Arista(origen="San Bernabe", destino="Talleres", coste=1.0, tipo="adyacente")
]