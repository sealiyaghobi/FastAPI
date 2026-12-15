from sqlalchemy.orm import Session
from app.models import Factor_Item, Factor
from app.schemas import FactorItemCreate, FactorItemOut
from sqlalchemy import delete, select, update, func
from app.log import log_decorator


def recalc_factor_total(db: Session, fid: int):
    total = db.scalar(
        select(func.coalesce(func.sum(Factor_Item.total), 0)).where(
            Factor_Item.fid == fid
        )
    )
    factor = db.get(Factor, fid)
    if factor:
        factor.total = total
        db.commit()


# Create ----------------------------------------
@log_decorator
def create_factor_item(db: Session, newFactorItem: FactorItemCreate):
    db_factor_item = Factor_Item(
        fid=newFactorItem.fid,
        pid=newFactorItem.pid,
        no=newFactorItem.no,
        price=newFactorItem.price,
        total=newFactorItem.no * newFactorItem.price,
    )
    db.add(db_factor_item)
    db.commit()
    recalc_factor_total(db, db_factor_item.fid)
    db.refresh(db_factor_item)
    return db_factor_item


# Read ------------------------------------------
@log_decorator
def get_factor_item_by_id(db: Session, myId: int):
    return db.get(Factor_Item, myId)


@log_decorator
def get_factor_item_by_fid(db: Session, myFid: int):
    sql = select(Factor_Item).where(Factor_Item.fid == myFid)
    return db.scalars(sql).all()


@log_decorator
def get_factor_items(db: Session):
    sql = select(Factor_Item)
    return db.scalars(sql).all()


# Delete ----------------------------------------
@log_decorator
def delete_factor_item_by_id(db: Session, myId: int):
    factor_item = db.get(Factor_Item, myId)
    if not factor_item:
        return None
    fid = factor_item.fid
    deleted = FactorItemOut.model_validate(factor_item)
    db.delete(factor_item)
    db.commit()
    recalc_factor_total(db, fid)
    return deleted
    # if factor_item:
    #     db.delete(factor_item)
    #     db.commit()
    # return factor_item


@log_decorator
def delete_factor_item_by_fid(db: Session, myFid: int):
    sql = delete(Factor_Item).where(Factor_Item.fid == myFid)
    result = db.execute(sql)
    db.commit()
    recalc_factor_total(db, myFid)
    return result.rowcount


@log_decorator
def delete_all_factor_items(db: Session):
    sql = delete(Factor_Item)
    result = db.execute(sql)
    db.execute(update(Factor).values(total=0))
    db.commit()
    return result.rowcount
    # deleted = db.query(Factor_Item).delete()
    # db.commit()
    # return deleted


def recalc_all_factor_totals(db: Session):
    ids = db.scalars(select(Factor.id)).all()
    for fid in ids:
        recalc_factor_total(db, fid)
    return len(ids)


# Update ----------------------------------------
@log_decorator
def update_factor_item(db: Session, myId: int, updatedItem: FactorItemCreate):
    db_factor_item = db.get(Factor_Item, myId)

    if db_factor_item:
        db_factor_item.no = updatedItem.no
        db_factor_item.price = updatedItem.price
        db_factor_item.total = updatedItem.no * updatedItem.price
        db.commit()
        recalc_factor_total(db, db_factor_item.fid)
        db.refresh(db_factor_item)
    return db_factor_item
