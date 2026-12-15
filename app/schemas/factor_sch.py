from pydantic import BaseModel, ConfigDict
from datetime import datetime
from .factor_item_sch import FactorItemOut


class FactorBase(BaseModel):
    cid: int


class FactorCreate(FactorBase):
    pass


class FactorOut(FactorBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    date: datetime
    total: int
    jalalidate: str

    factor_items: list[FactorItemOut] = []
