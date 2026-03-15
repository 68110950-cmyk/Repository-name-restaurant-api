from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import SessionLocal
import models

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_dashboard(db: Session = Depends(get_db)):

    total_sales = db.query(func.sum(models.Order.total_price)).scalar() or 0

    total_orders = db.query(models.Order).count()

    total_customers = db.query(models.Customer).count()

    total_menus = db.query(models.Menu).count()

    return {
        "ยอดขายทั้งหมด": total_sales,
        "จำนวนออเดอร์": total_orders,
        "จำนวนลูกค้า": total_customers,
        "จำนวนเมนู": total_menus
    }