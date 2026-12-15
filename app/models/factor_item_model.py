from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Factor_Item(Base):
    __tablename__ = "factor_items"

    id = Column(Integer, primary_key=True, index=True)
    fid = Column(Integer, ForeignKey("factors.id"))
    pid = Column(Integer, ForeignKey("products.id"))
    no = Column(Integer, nullable=False)
    price = Column(Integer, nullable=False)
    total = Column(Integer, nullable=False, default=0)

    factor = relationship("Factor", back_populates="factor_items")
    products = relationship("Product", back_populates="factoritem")
