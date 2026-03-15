from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models

router = APIRouter(
    prefix="/menus",
    tags=["Menus"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_menus(db: Session = Depends(get_db)):
    menus = db.query(models.Menu).all()
    return menus

@router.get("/search")
def search_menu(keyword: str, db: Session = Depends(get_db)):
    menus = db.query(models.Menu).filter(
        models.Menu.name.contains(keyword)
    ).all()
    return menus

@router.get("/{menu_id}")
def get_menu(menu_id: int, db: Session = Depends(get_db)):
    menu = db.query(models.Menu).filter(
        models.Menu.id == menu_id
    ).first()
    if not menu:
        raise HTTPException(status_code=404, detail="ไม่พบเมนู")
    return menu

@router.post("/")
def create_menu(
    name: str,
    description: str,
    price: float,
    category_id: int,
    db: Session = Depends(get_db)
):
    new_menu = models.Menu(
        name=name,
        description=description,
        price=price,
        category_id=category_id
    )

    db.add(new_menu)
    db.commit()
    db.refresh(new_menu)

    return {
        "message": "เพิ่มเมนูสำเร็จ",
        "menu": new_menu
    }

@router.put("/{menu_id}")
def update_menu(
    menu_id: int,
    name: str,
    description: str,
    price: float,
    category_id: int,
    db: Session = Depends(get_db)
):
    menu = db.query(models.Menu).filter(
        models.Menu.id == menu_id
    ).first()

    if not menu:
        raise HTTPException(status_code=404, detail="ไม่พบเมนู")

    menu.name = name
    menu.description = description
    menu.price = price
    menu.category_id = category_id

    db.commit()

    return {
        "message": "แก้ไขเมนูสำเร็จ"
    }

@router.delete("/{menu_id}")
def delete_menu(menu_id: int, db: Session = Depends(get_db)):
    menu = db.query(models.Menu).filter(
        models.Menu.id == menu_id
    ).first()

    if not menu:
        raise HTTPException(status_code=404, detail="ไม่พบเมนู")

    db.delete(menu)
    db.commit()

    return {
        "message": "ลบเมนูสำเร็จ"
    }