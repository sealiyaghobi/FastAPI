from pydantic import BaseModel, ConfigDict
from .factor_sch import FactorOut


class CustomerBase(BaseModel):
    name: str
    photopath: str


class VerifyPassword(BaseModel):
    password: str


class CustomerOut(CustomerBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    is_active: bool


class CustomerCreate(CustomerBase):
    password: str

    factors: list[FactorOut] = []
