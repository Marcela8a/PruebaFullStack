from sqlalchemy.orm import Session

from app.models.product import Product
from app.models.history import ProductHistory
from app.schemas.product_schema import ProductCreate, ProductUpdate


def get_products(
    db: Session,
    search: str = None
):

    query = db.query(Product).filter(
        Product.eliminado == False
    )

    if search:
        query = query.filter(
            Product.nombre.ilike(f"%{search}%")
        )

    return query.all()


def get_product(db: Session, product_id: int):

    return db.query(Product).filter(
        Product.id == product_id,
        Product.eliminado == False
    ).first()


def create_product(db: Session, product: ProductCreate):

    new_product = Product(
        nombre=product.nombre,
        descripcion=product.descripcion,
        precio=product.precio,
        stock=product.stock,
        estado=True,
        eliminado=False
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    history = ProductHistory(
        product_id=new_product.id,
        action="CREATE",
        description="Producto creado"
    )

    db.add(history)
    db.commit()

    return new_product


def update_product(
    db: Session,
    product_id: int,
    product_data: ProductUpdate
):

    product = get_product(db, product_id)

    if not product:
        return None

    product.nombre = product_data.nombre
    product.descripcion = product_data.descripcion
    product.precio = product_data.precio
    product.stock = product_data.stock

    db.commit()
    db.refresh(product)

    history = ProductHistory(
        product_id=product.id,
        action="UPDATE",
        description="Producto actualizado"
    )

    db.add(history)
    db.commit()

    return product


def delete_product(db: Session, product_id: int):

    product = get_product(db, product_id)

    if not product:
        return None

    history = ProductHistory(
        product_id=product.id,
        action="DELETE",
        description="Producto eliminado"
    )

    db.add(history)

    # Borrado lógico
    product.eliminado = True

    db.commit()

    return True


def change_status(db: Session, product_id: int):

    product = get_product(db, product_id)

    if not product:
        return None

    product.estado = not product.estado

    history = ProductHistory(
        product_id=product.id,
        action="STATUS_CHANGE",
        description="Cambio de estado del producto"
    )

    db.add(history)

    db.commit()
    db.refresh(product)

    return product


def get_history(
    db: Session,
    product_id: int
):

    return db.query(ProductHistory).filter(
        ProductHistory.product_id == product_id
    ).all()