from fastapi import FastAPI
from app.graph.build_graph import support_graph
from pydantic import BaseModel

app = FastAPI()

class MessageRequest(BaseModel):
    message : str

@app.get("/")
def read_root():
    return ("AI Support agent is running!")

@app.post("/classify")
def classify(request:MessageRequest):
    result= support_graph.invoke({
        "message" : request.message,
        "predicted_intent" : ""
    })
    return result