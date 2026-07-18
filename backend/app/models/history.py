from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database.database import Base


class ProductHistory(Base):

    __tablename__ = "product_history"

    id = Column(Integer, primary_key=True, index=True)

    product_id = Column(Integer, ForeignKey("products.id"))

    action = Column(String(30))

    description = Column(String(255))

    created_at = Column(DateTime(timezone=True), server_default=func.now())


    product = relationship(
        "Product",
        back_populates="history"
    )