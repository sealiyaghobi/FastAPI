from sqlalchemy.orm import Session
from sqlalchemy import delete, select
from app.models import Factor
from app.schemas import FactorCreate
from app.utils import date_converter
from app.log import log_decorator


# Create ----------------------------------------
@log_decorator
def create_factor(db: Session, newFactor: FactorCreate):
    db_factor = Factor(
        cid=newFactor.cid, total=0, jalalidate=date_converter.jalaliToday()
    )
    db.add(db_factor)
    db.commit()
    db.refresh(db_factor)
    return db_factor


# Read ------------------------------------------
@log_decorator
def get_factor_by_id(db: Session, myId: int):
    return db.get(Factor, myId)


@log_decorator
def get_factor_by_cid(db: Session, myCid: int):
    sql = select(Factor).where(Factor.cid == myCid)
    return db.scalars(sql).all()


@log_decorator
def get_factors(db):
    sql = select(Factor)
    return db.scalars(sql).all()


# Delete ----------------------------------------
@log_decorator
def delete_factor_by_id(db: Session, myId: int):
    factor = db.get(Factor, myId)
    if factor:
        db.delete(factor)
        db.commit()
    return factor


@log_decorator
def delete_all_factors(db: Session):
    deleted = db.query(Factor).delete()
    db.commit()
    return deleted


# Update ----------------------------------------
@log_decorator
def update_factor(db: Session, myId: int, total: int):
    db_factor = db.get(Factor, myId)

    if db_factor:
        db_factor.total = total
        db.commit()
        db.refresh(db_factor)
    return db_factor
