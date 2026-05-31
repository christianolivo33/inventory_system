from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas
from ..deps import get_current_user

router = APIRouter(prefix="/inventory", tags=["inventory"])


@router.post("/transaction")
def create_inventory_transaction(
    tx_in: schemas.InventoryTransactionCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    product = db.query(models.Product).filter(models.Product.id == tx_in.product_id).first()
    warehouse = db.query(models.Warehouse).filter(models.Warehouse.id == tx_in.warehouse_id).first()

    if not product or not warehouse:
        raise HTTPException(status_code=400, detail="Invalid product or warehouse")

    level = (
        db.query(models.InventoryLevel)
        .filter(
            models.InventoryLevel.product_id == product.id,
            models.InventoryLevel.warehouse_id == warehouse.id,
        )
        .first()
    )

    if not level:
        level = models.InventoryLevel(
            product_id=product.id,
            warehouse_id=warehouse.id,
            qty_on_hand=0,
        )
        db.add(level)
        db.flush()

    new_qty = level.qty_on_hand + tx_in.qty_change
    if new_qty < 0:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    level.qty_on_hand = new_qty

    tx = models.InventoryTransaction(
        product_id=product.id,
        warehouse_id=warehouse.id,
        qty_change=tx_in.qty_change,
        movement_type=tx_in.movement_type,
        reference=tx_in.reference,
    )
    db.add(tx)
    db.commit()
    db.refresh(level)
    return {"product_id": product.id, "warehouse_id": warehouse.id, "qty_on_hand": level.qty_on_hand}
