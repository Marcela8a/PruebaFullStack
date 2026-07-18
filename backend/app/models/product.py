from sqlalchemy import Column, Integer, String, Numeric, Boolean, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database.database import Base


class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    nombre = Column(String(100), nullable=False)

    descripcion = Column(String)

    precio = Column(Numeric(10, 2), nullable=False)

    stock = Column(Integer, nullable=False)

    estado = Column(Boolean, default=True)

    # Nuevo campo para borrado lógico
    eliminado = Column(Boolean, default=False)

    fecha_creacion = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    history = relationship(
        "ProductHistory",
        back_populates="product"
    )