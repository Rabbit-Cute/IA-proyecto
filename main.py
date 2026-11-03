from fastapi import FastAPI
from pydantic import BaseModel
from datos import Aristas,Arista

app = FastAPI()

GRAFO = {}
for arista in Aristas:
    if arista.origen not in GRAFO:
        GRAFO[arista.origen] = []
    GRAFO[arista.origen].append(arista)


class AnalyzeRequest(BaseModel):
    text : str


def analyze(req: AnalyzeRequest):
    return {
        

    }
