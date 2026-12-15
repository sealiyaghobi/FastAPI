from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
import app.crud as crud
from app.schemas import FactorItemCreate, FactorItemOut

router = APIRouter(prefix="/factor_items", tags=["This Is Factor Items Route"])


# Create ----------------------------------------
@router.post("/", response_model=FactorItemOut)
def create_factor_item(newfactor_item: FactorItemCreate, db: Session = Depends(get_db)):
    return crud.create_factor_item(db=db, newFactorItem=newfactor_item)


# Read ------------------------------------------
@router.get("/Id/{myId}", response_model=FactorItemOut)
def get_factor_item_by_id(myId: int, db: Session = Depends(get_db)):
    factor_item = crud.get_factor_item_by_id(db=db, myId=myId)
    if not factor_item:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, f"No Such factor_item with ID => ( {myId} )"
        )
    return factor_item


@router.get("/Fid/{myFid}", response_model=list[FactorItemOut])
def get_factor_items_by_fid(myFid: int, db: Session = Depends(get_db)):
    return crud.get_factor_item_by_fid(db=db, myFid=myFid)


@router.get("/", response_model=list[FactorItemOut])
def get_factor_items(db: Session = Depends(get_db)):
    return crud.get_factor_items(db=db)


# Delete ----------------------------------------
@router.delete("/")
def delete_all_factor_items(db: Session = Depends(get_db)):
    count = crud.delete_all_factor_items(db=db)
    return {"msg": f"{count} factor_items deleted successfully!"}


@router.delete("/Id/{myId}", response_model=FactorItemOut)
def delete_factor_item_by_id(myId: int, db: Session = Depends(get_db)):
    factor_item = crud.delete_factor_item_by_id(db=db, myId=myId)
    if not factor_item:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, f"No Such factor_item with ID => ( {myId} )"
        )
    return factor_item


@router.delete("/Fid/{myFid}")
def delete_factor_items_by_fid(myFid: int, db: Session = Depends(get_db)):
    count = crud.delete_factor_item_by_fid(db=db, myFid=myFid)
    return {"msg": f"{count} factor_items deleted successfully!"}


# Update ----------------------------------------
@router.put("/Id/{myId}", response_model=FactorItemOut)
def update_factor_item(
    myId: int, newfactor_item: FactorItemCreate, db: Session = Depends(get_db)
):
    factor_item = crud.update_factor_item(db=db, myId=myId, updatedItem=newfactor_item)
    if not factor_item:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, f"No Such factor_item with ID => ( {myId} )"
        )
    return factor_item
