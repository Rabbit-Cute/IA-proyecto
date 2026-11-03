from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class AnalyzeRequest(BaseModel):
    text : str


def analyze(req: AnalyzeRequest):
    return {
        

    }
