import re
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from costesAestrella import GRAFO, a_estrella
from fastapi.middleware.cors import CORSMiddleware 
from datos import NOMBRES, PUNTOS

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      
    allow_credentials=True,
    allow_methods=["*"],      
    allow_headers=["*"],      
)

class RutaRequest(BaseModel):
    inicio: str
    fin: str


class RutaResponse(BaseModel):
    camino: List[str]
    costo_total: float
    result: List[dict]


def nombre_de(nid):
    if nid in NOMBRES:
        return NOMBRES[nid]
    return re.sub(r"(?<!^)(?=[A-Z])", " ", nid)


def transbordoRuta(route):
    rutaTransbordo = []
    origen, currentLine = route[0].split("_")

    # buscar transbordo
    for i in range(len(route) - 1):
        _, currentLine = route[i].split("_")
        nextStation, nextLinea = route[i+1].split("_")
        
        # si cambia linea -> transbordo
        if currentLine != nextLinea:
            rutaTransbordo.append({
                "origen": origen,
                "transbordo": nextStation,
                "destino": nextStation,
                "linea": currentLine
            })
            origen = nextStation

    destino,finalLine = route[-1].split("_")
    if origen != destino or not rutaTransbordo:
        rutaTransbordo.append({
            "origen": origen,
            "transbordo": None,
            "destino": destino,
            "linea": finalLine
        })

    return rutaTransbordo


@app.post("/ruta")
def calcular_ruta(req: RutaRequest):
    def obtener_ids_posibles(nombre):
        if "_L" in nombre:
            return [nombre]
        
        names = []
        for linea in ["L1", "L2", "L3"]:
            fullnames = f"{nombre}_{linea}"
            if fullnames in GRAFO:
                names.append(fullnames)
        return names

    inicios = obtener_ids_posibles(req.inicio)
    fines = obtener_ids_posibles(req.fin)

    if not inicios or not fines:
        raise HTTPException(status_code=400, detail="El nombre de la estación no existe")

    bestCamino = None
    bestCoste = float('inf')

    for start in inicios: 
        for end in fines:
            camino, coste = a_estrella(start, end)
            if camino is not None and coste < bestCoste:
                bestCoste = coste
                bestCamino = camino

    if bestCamino is None:
        raise HTTPException(status_code=404, detail="No se encontró ruta")

    camino_limpio = [estacion.split("_")[0] for estacion in bestCamino]

    transRuta = transbordoRuta(bestCamino)
    return {"camino": camino_limpio,"costo_total": bestCoste,"result": transRuta}


@app.get("/estaciones")
def obtener_estaciones():
    salida = []

    for nodo in GRAFO.keys():
        nombre, linea = nodo.split("_")

        x, y = PUNTOS.get(nombre, [None, None])

        salida.append({
            "id": nombre,
            "nombre": nombre_de(nombre),
            "linea": linea,
            "x": x,
            "y": y,
        })

    return salida
