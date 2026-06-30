# 1. Usar una imagen oficial de Python ligera
FROM python:3.10-slim

# 2. Configurar el directorio de trabajo dentro del contenedor
WORKDIR /app

# 3. Copiar el archivo de requerimientos e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copiar el código fuente y la base de datos sintética
COPY main.py .
COPY pacientes.csv .

# 5. Exponer el puerto en el que corre FastAPI
EXPOSE 8000

# 6. Comando para arrancar Uvicorn en entornos en la nube (Host 0.0.0.0)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

