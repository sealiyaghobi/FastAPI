from fastapi import FastAPI
from app.database import engine, Base
from app import models
from app.routers import route_customer
from app.routers import route_factor
from app.routers import route_product
from app.routers import route_factor_item

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Shop Management API",
    description="A simple API for managing customers , Factors , and Products.",
    version="1.0.0",
)

app.include_router(route_customer.router)
app.include_router(route_factor_item.router)
app.include_router(route_product.router)
app.include_router(route_factor.router)


@app.get("/")
def root():
    return {"message": "welcome to the Shop Management API"}
