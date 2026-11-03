from dataclasses import dataclass

@dataclass
class Arista:
    origen: str
    destino: str
    coste: int
    tipo: str   # solo adyacente o transbordo

# todos los str sin acentos!!!

Aristas = [
    #LÍNEA 1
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
    
    Arista(origen="DelGolfo_L1", destino="FelixUGomez_L1", coste=2, tipo="adyacente"),
    Arista(origen="FelixUGomez_L1", destino="DelGolfo_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="FelixUGomez_L1", destino="ParqueFundidora_L1", coste=2, tipo="adyacente"),
    Arista(origen="ParqueFundidora_L1", destino="FelixUGomez_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="ParqueFundidora_L1", destino="YGriega_L1", coste=1, tipo="adyacente"),
    Arista(origen="YGriega_L1", destino="ParqueFundidora_L1", coste=1, tipo="adyacente"),
    
    Arista(origen="YGriega_L1", destino="EloyCavazos_L1", coste=3, tipo="adyacente"),
    Arista(origen="EloyCavazos_L1", destino="YGriega_L1", coste=3, tipo="adyacente"),
    
    Arista(origen="EloyCavazos_L1", destino="LerdoDeTejada_L1", coste=2, tipo="adyacente"),
    Arista(origen="LerdoDeTejada_L1", destino="EloyCavazos_L1", coste=2, tipo="adyacente"),
    
    Arista(origen="LerdoDeTejada_L1", destino="Exposicion_L1", coste=2, tipo="adyacente"),
    Arista(origen="Exposicion_L1", destino="LerdoDeTejada_L1", coste=2, tipo="adyacente"),

    #LÍNEA 2
    Arista(origen="Sendero_L2", destino="SantiagoTapia_L2", coste=2, tipo="adyacente"),
    Arista(origen="SantiagoTapia_L2", destino="Sendero_L2", coste=2, tipo="adyacente"),
    
    Arista(origen="SantiagoTapia_L2", destino="SanNicolas_L2", coste=1, tipo="adyacente"),
    Arista(origen="SanNicolas_L2", destino="SantiagoTapia_L2", coste=1, tipo="adyacente"),
    
    Arista(origen="SanNicolas_L2", destino="Anahuac_L2", coste=3, tipo="adyacente"),
    Arista(origen="Anahuac_L2", destino="SanNicolas_L2", coste=3, tipo="adyacente"),
    
    Arista(origen="Anahuac_L2", destino="Universidad_L2", coste=3, tipo="adyacente"),
    Arista(origen="Universidad_L2", destino="Anahuac_L2", coste=3, tipo="adyacente"),
    
    Arista(origen="Universidad_L2", destino="NinosHeroes_L2", coste=2, tipo="adyacente"),
    Arista(origen="NinosHeroes_L2", destino="Universidad_L2", coste=2, tipo="adyacente"),
    
    Arista(origen="NinosHeroes_L2", destino="Regina_L2", coste=1, tipo="adyacente"),
    Arista(origen="Regina_L2", destino="NinosHeroes_L2", coste=1, tipo="adyacente"),
    
    Arista(origen="Regina_L2", destino="GeneralAnaya_L2", coste=2, tipo="adyacente"),
    Arista(origen="GeneralAnaya_L2", destino="Regina_L2", coste=2, tipo="adyacente"),
    
    Arista(origen="GeneralAnaya_L2", destino="Cuauhtemoc_L2", coste=2, tipo="adyacente"),
    Arista(origen="Cuauhtemoc_L2", destino="GeneralAnaya_L2", coste=2, tipo="adyacente"),
    
    Arista(origen="Cuauhtemoc_L2", destino="Alameda_L2", coste=2, tipo="adyacente"),
    Arista(origen="Alameda_L2", destino="Cuauhtemoc_L2", coste=2, tipo="adyacente"),
    
    Arista(origen="Alameda_L2", destino="Fundadores_L2", coste=1, tipo="adyacente"),
    Arista(origen="Fundadores_L2", destino="Alameda_L2", coste=1, tipo="adyacente"),
    
    Arista(origen="Fundadores_L2", destino="PadreMier_L2", coste=1, tipo="adyacente"),
    Arista(origen="PadreMier_L2", destino="Fundadores_L2", coste=1, tipo="adyacente"),
    
    Arista(origen="PadreMier_L2", destino="GeneralIZaragoza_L2", coste=1, tipo="adyacente"),
    Arista(origen="GeneralIZaragoza_L2", destino="PadreMier_L2", coste=1, tipo="adyacente"),

    #LÍNEA 3
    Arista(origen="GeneralIZaragoza_L3", destino="SantaLucia_L3", coste=3, tipo="adyacente"),
    Arista(origen="SantaLucia_L3", destino="GeneralIZaragoza_L3", coste=3, tipo="adyacente"),
    
    Arista(origen="SantaLucia_L3", destino="ColoniaObrera_L3", coste=1, tipo="adyacente"),
    Arista(origen="ColoniaObrera_L3", destino="SantaLucia_L3", coste=1, tipo="adyacente"),
    
    Arista(origen="ColoniaObrera_L3", destino="FelixUGomez_L3", coste=1, tipo="adyacente"),
    Arista(origen="FelixUGomez_L3", destino="ColoniaObrera_L3", coste=1, tipo="adyacente"),
    
    Arista(origen="FelixUGomez_L3", destino="Metalurgicos_L3", coste=1, tipo="adyacente"),
    Arista(origen="Metalurgicos_L3", destino="FelixUGomez_L3", coste=1, tipo="adyacente"),
    
    Arista(origen="Metalurgicos_L3", destino="Moderna_L3", coste=3, tipo="adyacente"),
    Arista(origen="Moderna_L3", destino="Metalurgicos_L3", coste=3, tipo="adyacente"),
    
    Arista(origen="Moderna_L3", destino="RuizCortines_L3", coste=1, tipo="adyacente"),
    Arista(origen="RuizCortines_L3", destino="Moderna_L3", coste=1, tipo="adyacente"),
    
    Arista(origen="RuizCortines_L3", destino="LosAngeles_L3", coste=2, tipo="adyacente"),
    Arista(origen="LosAngeles_L3", destino="RuizCortines_L3", coste=2, tipo="adyacente"),
    
    Arista(origen="LosAngeles_L3", destino="HospitalMetropolitano_L3", coste=2, tipo="adyacente"),
    Arista(origen="HospitalMetropolitano_L3", destino="LosAngeles_L3", coste=2, tipo="adyacente"),

    #TRANSBORDOS
    Arista(origen="Cuauhtemoc_L1", destino="Cuauhtemoc_L2", coste=2, tipo="transbordo"),
    Arista(origen="Cuauhtemoc_L2", destino="Cuauhtemoc_L1", coste=2, tipo="transbordo"),
    
    Arista(origen="GeneralIZaragoza_L2", destino="GeneralIZaragoza_L3", coste=2, tipo="transbordo"),
    Arista(origen="GeneralIZaragoza_L3", destino="GeneralIZaragoza_L2", coste=2, tipo="transbordo"),
    
    Arista(origen="FelixUGomez_L1", destino="FelixUGomez_L3", coste=2, tipo="transbordo"),
    Arista(origen="FelixUGomez_L3", destino="FelixUGomez_L1", coste=2, tipo="transbordo")
]

