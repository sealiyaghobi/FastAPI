from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Factor(Base):
    __tablename__ = "factors"

    id = Column(Integer, primary_key=True, index=True)
    cid = Column(Integer, ForeignKey("customers.id"))
    date = Column(String, nullable=False, default=datetime.utcnow)
    total = Column(Integer, nullable=False, default=0)
    jalalidate = Column(String, default="")

    customer = relationship("Customer", back_populates="factors")
    factor_items = relationship("Factor_Item", back_populates="factor")
