from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
import app.crud as crud
from app.schemas import CustomerCreate, CustomerOut, VerifyPassword
from app.utils import security

router = APIRouter(prefix="/customers", tags=["This Is Customers Route"])


# Create ----------------------------------------
@router.post("/", response_model=CustomerOut)
def create_customer(inCustomer: CustomerCreate, db: Session = Depends(get_db)):
    new_customer = crud.create_customer(db=db, newCustomer=inCustomer)
    return new_customer


# Read ------------------------------------------
@router.get("/", response_model=list[CustomerOut])
def get_customers(db: Session = Depends(get_db)):
    return crud.get_customers(db=db)


@router.post("/VerifyId/{myId}")
def verify_customer_password(
    myId: int, data: VerifyPassword, db: Session = Depends(get_db)
):
    customer = crud.get_customer_by_id(db=db, myId=myId)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No Such Customer with ID => ({myId})",
        )
    valid = security.verify_password(
        plain_password=data.password, hashed_password=customer.password
    )
    return {"valid": valid}


@router.get("/Id/{myId}", response_model=CustomerOut)
def get_customer_by_id(myId: int, db: Session = Depends(get_db)):
    customer = crud.get_customer_by_id(db=db, myId=myId)
    if customer:
        return customer
    else:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, f"No Such Customer with ID => ( {myId} )"
        )


@router.get("/{myName}", response_model=list[CustomerOut])
def get_customer_by_name(myName: str, db: Session = Depends(get_db)):
    return crud.get_customer_by_name(db=db, myName=myName)


# Delete ----------------------------------------
@router.delete("/")
def delete_all_customers(db: Session = Depends(get_db)):
    count = crud.delete_all_customers(db=db)
    return {"msg": f"{count} customers have deleted succesfully!"}


@router.delete("/{myId}", response_model=CustomerOut)
def delete_customer(myId: int, db: Session = Depends(get_db)):
    customer = crud.delete_customer_by_id(db=db, myId=myId)
    if customer:
        return customer
    else:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, f"No Such Customer with ID => ( {myId} )"
        )


# Update ----------------------------------------
@router.put("/", response_model=CustomerOut)
def update_customer(
    myId: int, inCustomer: CustomerCreate, db: Session = Depends(get_db)
):
    customer = crud.update_customer(db=db, myId=myId, updated_customer=inCustomer)
    if customer:
        return customer
    else:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, f"No Such Customer with ID => ( {myId} )"
        )


@router.put("/{myId}", response_model=CustomerOut)
def update_customer_toggle_activate(myId: int, db: Session = Depends(get_db)):
    customer = crud.update_customer_toggle_active(db=db, myId=myId)
    if customer:
        return customer
    else:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, f"No Such Customer with ID => ( {myId} )"
        )
