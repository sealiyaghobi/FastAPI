from sqlalchemy.orm import Session
from app.models import Product
from app.schemas import ProductCreate
from sqlalchemy import delete, select
from app.log import log_decorator


# Create ----------------------------------------
@log_decorator
def create_product(db: Session, newProduct: ProductCreate):
    db_product = Product(name=newProduct.name, price=newProduct.price)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


# Read ------------------------------------------
@log_decorator
def get_product_by_id(db: Session, myId: int):
    return db.get(Product, myId)


@log_decorator
def get_product_by_name(db: Session, myName: str):
    sql = select(Product).where(Product.name == myName).order_by(Product.name)
    return db.scalars(sql).all()


@log_decorator
def get_product_by_price(db: Session, myPrice: int):
    return db.query(Product).filter(Product.price == myPrice).all()


@log_decorator
def get_products(db: Session):
    sql = select(Product).order_by(Product.name)
    return db.scalars(sql).all()


@log_decorator
def search_products(db: Session, name: str | None = None, price: float | None = None):
    sql = select(Product)
    if name:
        sql = sql.where(Product.name.ilike(f"%{name.strip()}%"))
    if price is not None:
        sql = sql.where(Product.price == price)
    return db.scalars(sql.order_by(Product.name)).all()


# Delete ----------------------------------------
@log_decorator
def delete_product_by_id(db: Session, myId: int):
    product = db.get(Product, myId)
    if product:
        db.delete(product)
        db.commit()
    return product


@log_decorator
def delete_all_products(db: Session):
    deleted = db.query(Product).delete()
    db.commit()
    return deleted


# Update ----------------------------------------
@log_decorator
def update_product(db: Session, myId: int, updateProduct: ProductCreate):
    db_product = db.get(Product, myId)

    if db_product:
        db_product.name = updateProduct.name
        db_product.price = updateProduct.price
        db.commit()
        db.refresh(db_product)
    return db_product
