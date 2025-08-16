from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()




@app.get("/navneet")
def add(a:int,b:int):
    return a+b


class subtractModel(BaseModel):
    a:int
    b:int

def subtract(a:int,b:int):
    return a-b
@app.post("/subtract")
def subtract_numbers(model:subtractModel):
    return subtract(model.a,model.b)
print(add(3,4))    

    