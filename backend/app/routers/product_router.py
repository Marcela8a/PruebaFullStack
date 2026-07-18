from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session


from app.database.database import get_db
from app.schemas.product_schema import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)

from app.services import product_service


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)



@router.get("/", response_model=list[ProductResponse])
def get_products(
    search: str = Query(None),
    db: Session = Depends(get_db)
):

    return product_service.get_products(
        db,
        search
    )



@router.get("/{id}", response_model=ProductResponse)
def get_product(
    id: int,
    db: Session = Depends(get_db)
):

    product = product_service.get_product(db, id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return product



@router.post("/", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    return product_service.create_product(
        db,
        product
    )



@router.put("/{id}", response_model=ProductResponse)
def update_product(
    id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):

    result = product_service.update_product(
        db,
        id,
        product
    )


    if not result:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )


    return result



@router.delete("/{id}")
def delete_product(
    id: int,
    db: Session = Depends(get_db)
):

    result = product_service.delete_product(
        db,
        id
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )


    return {
        "message": "Producto eliminado"
    }



@router.patch("/{id}/status", response_model=ProductResponse)
def change_status(
    id: int,
    db: Session = Depends(get_db)
):

    result = product_service.change_status(
        db,
        id
    )


    if not result:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )


    return result

@router.get("/{id}/history")
def get_product_history(
    id: int,
    db: Session = Depends(get_db)
):

    result = product_service.get_history(
        db,
        id
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Historial no encontrado"
        )

    return result