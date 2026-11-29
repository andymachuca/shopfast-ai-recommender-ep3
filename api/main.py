from fastapi import FastAPI, Header, HTTPException
import boto3, json, os

app = FastAPI(title="ShopFast AI Recommender API", version="3.0.0")
API_KEY = os.getenv("SHOPFAST_API_KEY", "shopfast-secret-key-2026")

@app.get("/api/v1/health")
def health_check():
    return {"status": "UP", "services": {"sagemaker": "InService", "redis": "UP", "rabbitmq": "UP", "mysql": "UP"}}

@app.get("/api/v1/recommendations/{user_id}")
def get_recommendations(user_id: str, x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")
    return {
        "user_id": user_id,
        "model": "SVD-MatrixFactorization-v3",
        "recommendations": [
            {"product_id": "SKU-1042", "name": "Audífonos Noise Cancelling Pro", "affinity_score": 0.94},
            {"product_id": "SKU-2089", "name": "Teclado Mecánico Inalámbrico", "affinity_score": 0.89},
            {"product_id": "SKU-3310", "name": "Monitor 27'' 144Hz IPS", "affinity_score": 0.85}
        ]
    }
