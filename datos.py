from dataclasses import dataclass

@dataclass
class Arista:
    origen: str
    destino: str
    coste: int
    tipo: str   # solo adyacente o transbordo


# todos los str sin acentos!!!

Aristas = [
    #----LÍNEA 1----
    Arista(origen="Talleres_L1", destino="SanBernabe_L1", coste=3, tipo="adyacente"),
    Arista(origen="SanBernabe_L1", destino="Talleres_L1", coste=3, tipo="adyacente"),
    
    Arista(origen="SanBernabe_L1", destino="UnidadModelo_L1", coste=2, tipo="adyacente"),
    Arista(origen="UnidadModelo_L1", destino="SanBernabe_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="UnidadModelo_L1", destino="Aztlan_L1", coste=2, tipo="adyacente"),
    Arista(origen="Aztlan_L1", destino="UnidadModelo_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="Aztlan_L1", destino="Penitenciaria_L1", coste=2, tipo="adyacente"),
    Arista(origen="Penitenciaria_L1", destino="Aztlan_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="Penitenciaria_L1", destino="AlfonsoReyes_L1", coste=2, tipo="adyacente"),
    Arista(origen="AlfonsoReyes_L1", destino="Penitenciaria_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="AlfonsoReyes_L1", destino="Mitras_L1", coste=1, tipo="adyacente"),
    Arista(origen="Mitras_L1", destino="AlfonsoReyes_L1", coste=1, tipo="adyacente"),
    
    Arista(origen="Mitras_L1", destino="SimonBolivar_L1", coste=1, tipo="adyacente"),
    Arista(origen="SimonBolivar_L1", destino="Mitras_L1", coste=1, tipo="adyacente"),
    
    Arista(origen="SimonBolivar_L1", destino="Hospital_L1", coste=2, tipo="adyacente"),
    Arista(origen="Hospital_L1", destino="SimonBolivar_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="Hospital_L1", destino="Edison_L1", coste=2, tipo="adyacente"),
    Arista(origen="Edison_L1", destino="Hospital_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="Edison_L1", destino="Central_L1", coste=1, tipo="adyacente"),
    Arista(origen="Central_L1", destino="Edison_L1", coste=1, tipo="adyacente"),
    
    Arista(origen="Central_L1", destino="Cuauhtemoc_L1", coste=1, tipo="adyacente"),
    Arista(origen="Cuauhtemoc_L1", destino="Central_L1", coste=1, tipo="adyacente"),
    
    Arista(origen="Cuauhtemoc_L1", destino="DelGolfo_L1", coste=2, tipo="adyacente"),
    Arista(origen="DelGolfo_L1", destino="Cuauhtemoc_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="DelGolfo_L1", destino="FelixUrestiGomez_L1", coste=2, tipo="adyacente"),
    Arista(origen="FelixUrestiGomez_L1", destino="DelGolfo_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="FelixUrestiGomez_L1", destino="ParqueFundidora_L1", coste=2, tipo="adyacente"),
    Arista(origen="ParqueFundidora_L1", destino="FelixUrestiGomez_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="ParqueFundidora_L1", destino="YGriega_L1", coste=1, tipo="adyacente"),
    Arista(origen="YGriega_L1", destino="ParqueFundidora_L1", coste=1, tipo="adyacente"),
    
    Arista(origen="YGriega_L1", destino="EloyCavazos_L1", coste=3, tipo="adyacente"),
    Arista(origen="EloyCavazos_L1", destino="YGriega_L1", coste=3, tipo="adyacente"),
    
    Arista(origen="EloyCavazos_L1", destino="LerdoDeTejada_L1", coste=2, tipo="adyacente"),
    Arista(origen="LerdoDeTejada_L1", destino="EloyCavazos_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="LerdoDeTejada_L1", destino="Exposicion_L1", coste=2, tipo="adyacente"),
    Arista(origen="Exposicion_L1", destino="LerdoDeTejada_L1", coste=2, tipo="adyacente"),

    #----LÍNEA 2----

    #----LÍNEA 3----

]

