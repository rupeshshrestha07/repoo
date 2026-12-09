from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message":"Hello, World"}

@app.get("/about")
def about():
    return {"Name":"Rupesh Shrestsha"}

@app.get("/student")
def student():
    return {"roll no":"30"}