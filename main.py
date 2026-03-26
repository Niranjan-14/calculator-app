from fastapi import FastAPI
import math

app = FastAPI()
db = {}

def add(a: int, b:int):
    return {"result" :a+b}
    

def sub(a: int, b:int):
    return {"result" :a-b}

def multiply(a:int, b:int):
    return {"result" :a*b}

def div(a:int, b:int):
    if b == 0:
       return {"error": "Cannot divide by zero"}
    else:
        return {"result" :a/b}

@app.post("/calculate")
def calcualte(val: str, a:int, b:int):
    if not val or val == "":
        return
    if val == "add":
        return add(a,b)
    elif val == "sub":
        return sub(a,b)
    elif val == "mul":
        return multiply(a,b)
    elif val == "div":
        return div(a,b)
    else:
        return "give valid option"
