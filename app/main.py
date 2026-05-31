from fastapi import FastAPI
from .database import Base, engine
from .routers import products, inventory, auth_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Advanced Inventory System")

app.include_router(auth_routes.router)
app.include_router(products.router)
app.include_router(inventory.router)
