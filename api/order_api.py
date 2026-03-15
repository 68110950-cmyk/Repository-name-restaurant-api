from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models
from datetime import datetime

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_orders(db: Session = Depends(get_db)):
    orders = db.query(models.Order).all()
    return orders

@router.get("/{order_id}")
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(models.Order).filter(
        models.Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(status_code=404, detail="ไม่พบออเดอร์")

    return order

@router.post("/")
def create_order(
    customer_id: int,
    total_price: float,
    db: Session = Depends(get_db)
):

    new_order = models.Order(
        customer_id=customer_id,
        total_price=total_price,
        created_at=datetime.now()
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return {
        "message": "สร้างออเดอร์สำเร็จ",
        "order": new_order
    }

@router.delete("/{order_id}")
def delete_order(order_id: int, db: Session = Depends(get_db)):

    order = db.query(models.Order).filter(
        models.Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(status_code=404, detail="ไม่พบออเดอร์")

    db.delete(order)
    db.commit()

    return {
        "message": "ลบออเดอร์สำเร็จ"
    }

@router.get("/customer/{customer_id}")
def get_customer_orders(customer_id: int, db: Session = Depends(get_db)):

    orders = db.query(models.Order).filter(
        models.Order.customer_id == customer_id
    ).all()

    return orders