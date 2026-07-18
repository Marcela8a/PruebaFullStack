from pydantic import BaseModel, Field
from datetime import datetime
from decimal import Decimal


class ProductBase(BaseModel):

    nombre: str = Field(..., max_length=100)

    descripcion: str | None = None

    precio: Decimal = Field(..., gt=0)

    stock: int = Field(..., ge=0)


class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    pass


class ProductResponse(ProductBase):

    id: int

    estado: bool

    fecha_creacion: datetime


    class Config:
        from_attributes = True