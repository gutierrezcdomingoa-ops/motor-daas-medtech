from fastapi import FastAPI, HTTPException, Query
import pandas as pd
import os
import uvicorn

app = FastAPI(
    title="Motor DaaS MedTech v1.0",
    description="API de distribución de datos médicos sintéticos",
    version="1.0.0"
)

CSV_PATH = "pacientes.csv"

@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido al Motor DaaS MedTech",
        "estado": "Servidor en línea",
        "documentacion": "/docs"
    }

@app.get("/pacientes")
def obtener_pacientes(
    diagnostico: str = Query(None, description="Filtrar por diagnóstico"),
    limite: int = Query(10, ge=1, le=100)
):
    if not os.path.exists(CSV_PATH):
        raise HTTPException(status_code=500, detail="Falta el archivo pacientes.csv")
    
    df = pd.read_csv(CSV_PATH)
    
    if diagnostico:
        df = df[df["diagnostico"].str.lower() == diagnostico.lower()]
        
    datos_finales = df.head(limite).to_dict(orient="records")
    return {"total_encontrados": len(df), "datos": datos_finales}

# ESTO ES LO QUE ENCIENDE EL SERVIDOR (No lo borres)
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
