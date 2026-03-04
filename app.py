from fastapi import FastAPI
from pydantic import BaseModel
from model import search

app = FastAPI()

class Query(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Semantic Search API running"}

@app.post("/search")
def semantic_search(q: Query):
    result = search(q.text)
    return {"result": result}