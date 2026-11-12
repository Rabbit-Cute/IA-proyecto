from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from costesAestrella import GRAFO, a_estrella
from fastapi.middleware.cors import CORSMiddleware 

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
    mensaje: str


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

    mejor_camino = None
    mejor_coste = float('inf')

    for start in inicios: 
        for end in fines:
            camino, coste = a_estrella(start, end)
            if camino is not None and coste < mejor_coste:
                mejor_coste = coste
                mejor_camino = camino

    if mejor_camino is None:
        raise HTTPException(status_code=404, detail="No se encontró ruta")

    camino_limpio = [estacion.split("_")[0] for estacion in mejor_camino]

    return {"camino": camino_limpio,"costo_total": mejor_coste}