from sqlalchemy.orm import Session
from app.models import Customer
from app.schemas import CustomerCreate
from app.utils import security
from app.log import log_decorator


# Create ----------------------------------------
@log_decorator
def create_customer(db: Session, newCustomer: CustomerCreate):
    db_customer = Customer(
        name=newCustomer.name, password=security.hash_password(newCustomer.password)
    )
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer


# Read ------------------------------------------
def get_customer_by_id(db: Session, myId: int):
    return db.get(Customer, myId)


def get_customer_by_name(db: Session, myName: str):
    return db.query(Customer).filter(Customer.name.ilike(f"%{myName}%")).all()


def get_customers(db):
    return db.query(Customer).all()


# Delete ----------------------------------------
def delete_customer_by_id(db: Session, myId: int):
    customer = db.get(Customer, myId)
    if customer:
        db.delete(customer)
        db.commit()
    return customer


def delete_all_customers(db: Session):
    deleted = db.query(Customer).delete()
    db.commit()
    return deleted


# Update ----------------------------------------
def update_customer(db: Session, myId: int, updated_customer: CustomerCreate):
    db_customer = db.get(Customer, myId)

    if db_customer:
        db_customer.name = updated_customer.name
        db_customer.password = security.hash_password(updated_customer.password)
        db.commit()
        db.refresh(db_customer)
        return db_customer


def update_customer_toggle_active(db: Session, myId: int):
    db_customer = db.get(Customer, myId)

    if db_customer:
        db_customer.is_active = not db_customer.is_active
        db.commit()
        db.refresh(db_customer)

    return db_customer
