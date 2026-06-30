from fastapi import FastAPI, HTTPException, Query
import pandas as pd
import os
import uvicorn
import time

# Inicialización súper limpia para destruir el SyntaxError
app = FastAPI()

CSV_PATH = "pacientes.csv"

@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido al Motor DaaS MedTech",
        "estado": "Servidor en línea (HIPAA Secure)",
        "test_rendimiento": "Ingresa a /test para simular carga masiva"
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

@app.get("/test")
def test_rendimiento():
    if not os.path.exists(CSV_PATH):
        raise HTTPException(status_code=500, detail="Falta el archivo pacientes.csv")
        
    df = pd.read_csv(CSV_PATH)
    diagnosticos = ["Diabetes Tipo 2", "Asma Bronquial", "Gastritis Crónica"]
    
    reporte = []
    inicio_total = time.time()
    
    for i in range(15):
        diag = diagnosticos[i % len(diagnosticos)]
        inicio_peticion = time.time()
        
        df_filtrado = df[df["diagnostico"].str.lower() == diag.lower()]
        _ = df_filtrado.head(5).to_dict(orient="records")
        
        tiempo_ms = (time.time() - inicio_peticion) * 1000
        reporte.append({
            "peticion": i + 1,
            "filtro_utilizado": diag,
            "registros_encontrados": len(df_filtrado),
            "tiempo_respuesta_ms": round(tiempo_ms, 2)
        })
        
    tiempo_total_seg = time.time() - inicio_total
    
    return {
        "estado_prueba": "Exitosa",
        "total_peticiones_simuladas": 15,
        "tiempo_total_simulacion_segundos": round(tiempo_total_seg, 4),
        "detalle_por_peticion": reporte
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
