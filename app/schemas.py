from pydantic import BaseModel
from typing import Optional


class ProductBase(BaseModel):
    sku: str
    name: str
    description: Optional[str] = None
    category: Optional[str] = None
    cost: float
    price: float
    barcode: Optional[str] = None


class ProductCreate(ProductBase):
    pass


class ProductRead(ProductBase):
    id: int

    class Config:
        orm_mode = True


class WarehouseBase(BaseModel):
    name: str
    location: Optional[str] = None


class WarehouseCreate(WarehouseBase):
    pass


class WarehouseRead(WarehouseBase):
    id: int

    class Config:
        orm_mode = True


class InventoryTransactionCreate(BaseModel):
    product_id: int
    warehouse_id: int
    qty_change: int
    movement_type: str
    reference: Optional[str] = None
