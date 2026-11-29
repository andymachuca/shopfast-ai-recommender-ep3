# ShopFast AI Recommender System (EP3 - ITY1102)

Sistema empresarial de recomendación de productos en tiempo real para e-commerce basado en Filtrado Colaborativo (**SVD**), desplegado sobre **AWS SageMaker**, **FastAPI**, **RabbitMQ**, **Redis** y **Streamlit**.

## Arquitectura del Sistema
- **Modelo IA:** Matrix Factorization SVD (`scikit-surprise 1.1.3`, 50 factores latentes, 20 épocas) desplegado en AWS SageMaker (`ml.t3.medium`).
- **API REST:** FastAPI con documentación OpenAPI/Swagger (`/docs`), autenticación por `X-API-Key` + JWT y Rate Limiting (100 req/min).
- **Mensajería Distribuida:** RabbitMQ para ingesta asíncrona de eventos de clics y compras (`POST /api/v1/interactions`).
- **Caché y Resiliencia:** Redis para almacenamiento temporal de recomendaciones y mecanismo de *Fallback* automático (< 50 ms).
- **Dashboard:** Interfaz analítica en Streamlit para simulación en vivo y monitoreo de KPIs comerciales.

## Despliegue Rápido con Docker
```bash
# 1. Clonar repositorio
git clone [https://github.com/andymachuca/shopfast-ai-recommender-ep3.git](https://github.com/andymachuca/shopfast-ai-recommender-ep3.git)
cd shopfast-ai-recommender-ep3

# 2. Levantar servicios con Docker Compose
docker-compose up --build -d

Endpoints Principales
GET /api/v1/recommendations/{user_id} — Retorna Top-10 productos recomendados con score de afinidad.

POST /api/v1/interactions — Publica interacción en cola de RabbitMQ (HTTP 202).

GET /api/v1/metrics/business — Métricas de conversión y latencia para dashboard.

GET /api/v1/health — Estado operativo de SageMaker, Redis, RabbitMQ y MySQL.
