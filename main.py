from fastapi import FastAPI, HTTPException
import pandas as pd

app = FastAPI(
    title="Motor DaaS MedTech v2.0",
    description="API de microdatos médicos avanzados con cumplimiento HIPAA"
)

@app.get("/")
def inicio():
    return {"mensaje": "Motor DaaS MedTech Operativo v2.0"}

@app.get("/pacientes")
def obtener_pacientes(limite: int = 10):
    try:
        # Cambiamos el archivo al nuevo que acabas de generar
        df = pd.read_csv("pacientes_avanzados.csv")
        
        # Convertimos las filas seleccionadas a un diccionario JSON
        datos = df.head(limite).to_dict(orient="records")
        return datos
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al leer la base de datos médica: {str(e)}")
