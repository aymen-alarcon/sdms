from fastapi import FastAPI

app = FastAPI(title="SDMS API")

@app.get("/")

def root():
    return {"message": "Bienvenue dans Smart Delivery Management System"}