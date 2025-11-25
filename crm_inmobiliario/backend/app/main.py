from fastapi import FastAPI

app = FastAPI(title="CRM Inmobiliario")

@app.get("/")
def home():
    return {"message": "CRM funcionando"}
