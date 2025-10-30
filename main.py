from fastapi import FastAPI

app = FastAPI(title="Sistema de Biblioteca")

@app.get("/")
def root():
    return {"mensaje": "Bienvenido al sistema de biblioteca"