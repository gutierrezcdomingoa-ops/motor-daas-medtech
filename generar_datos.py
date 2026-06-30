import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# 1. Configuración de parámetros
NUM_REGISTROS = 1000
random.seed(42)
np.random.seed(42)

# 2. Listas de datos realistas para el contexto de salud
nombres = ["Juan", "María", "Carlos", "Ana", "Luis", "Diana", "Andrés", "Laura", "Pedro", "Sofía"]
apellidos = ["Gómez", "Rodríguez", "López", "Martínez", "Pérez", "García", "Sánchez", "Ramírez", "Torres", "Díaz"]
diagnosticos = ["Diabetes Tipo 2", "Hiperversión Arterial", "Asma Bronquial", "Insuficiencia Cardíaca", "Gastritis Crónica"]
hospitales = ["Hospital Central", "Clínica del Norte", "Fundación Salud", "Centro Médico San José"]

# 3. Generación de datos sintéticos
datos = []
fecha_base = datetime(2025, 1, 1)

for i in range(NUM_REGISTROS):
    id_paciente = f"PAC-{1000 + i}"
    nombre_completo = f"{random.choice(nombres)} {random.choice(apellidos)}"
    edad = random.randint(18, 85)
    genero = random.choice(["M", "F"])
    diagnostico = random.choice(diagnosticos)
    hospital = random.choice(hospitales)
    
    # Generar una fecha de ingreso aleatoria en los últimos meses
    dias_aleatorios = random.randint(0, 500)
    fecha_ingreso = (fecha_base + timedelta(days=dias_aleatorios)).strftime("%Y-%m-%d")
    
    # Simular constantes vitales lógicas usando NumPy (distribución normal)
    presion_sistolica = int(np.random.normal(120, 15))
    presion_diastolica = int(np.random.normal(80, 10))
    presion_arterial = f"{presion_sistolica}/{presion_diastolica}"
    
    datos.append([id_paciente, nombre_completo, edad, genero, diagnostico, presion_arterial, fecha_ingreso, hospital])

# 4. Crear el DataFrame de Pandas y exportar a CSV
columnas = ["id_paciente", "nombre", "edad", "genero", "diagnostico", "presion_arterial", "fecha_ingreso", "hospital"]
df = pd.DataFrame(datos, columns=columnas)

# Guardar en la misma carpeta del proyecto
df.to_csv("pacientes.csv", index=False)
print(f"¡Éxito! Archivo 'pacientes.csv' creado con {NUM_REGISTROS} registros sintéticos.")
