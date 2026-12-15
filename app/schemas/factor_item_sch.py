from pydantic import BaseModel, ConfigDict


class FactorItemBase(BaseModel):
    pid: int
    fid: int
    no: int
    price: int
    total: int


class FactorItemCreate(FactorItemBase):
    pass


class FactorItemOut(FactorItemBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
