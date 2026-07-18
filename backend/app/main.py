from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import engine, Base
from app.models.product import Product
from app.models.history import ProductHistory
from app.routers.product_router import router as product_router


app = FastAPI(
    title="CRUD Products API",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(product_router)

@app.get("/")
def root():
    return {
        "message": "API funcionando correctamente"
    }

    