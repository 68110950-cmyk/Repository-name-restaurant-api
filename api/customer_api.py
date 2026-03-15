from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models

router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_customers(db: Session = Depends(get_db)):
    customers = db.query(models.Customer).all()
    return customers

@router.get("/{customer_id}")
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    customer = db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="ไม่พบลูกค้า")

    return customer

@router.post("/")
def create_customer(
    name: str,
    phone: str,
    address: str,
    db: Session = Depends(get_db)
):
    new_customer = models.Customer(
        name=name,
        phone=phone,
        address=address
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    return {
        "message": "เพิ่มลูกค้าสำเร็จ",
        "customer": new_customer
    }

@router.put("/{customer_id}")
def update_customer(
    customer_id: int,
    name: str,
    phone: str,
    address: str,
    db: Session = Depends(get_db)
):

    customer = db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="ไม่พบลูกค้า")

    customer.name = name
    customer.phone = phone
    customer.address = address

    db.commit()

    return {
        "message": "แก้ไขข้อมูลลูกค้าสำเร็จ"
    }

@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(get_db)):

    customer = db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="ไม่พบลูกค้า")

    db.delete(customer)
    db.commit()

    return {
        "message": "ลบลูกค้าสำเร็จ"
    }

@router.get("/search/")
def search_customer(keyword: str, db: Session = Depends(get_db)):

    customers = db.query(models.Customer).filter(
        models.Customer.name.contains(keyword)
    ).all()

    return customers