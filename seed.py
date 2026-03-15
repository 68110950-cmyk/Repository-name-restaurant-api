from database import SessionLocal, engine, Base
import models
from auth import hash_password
from datetime import datetime, timedelta
import random

Base.metadata.create_all(bind=engine)
db = SessionLocal()

# ---------------- USERS ----------------
users = [
    models.User(username="admin", password=hash_password("1234"), role="admin"),
    models.User(username="manager", password=hash_password("1234"), role="admin"),
    models.User(username="staff1", password=hash_password("1234"), role="user"),
    models.User(username="staff2", password=hash_password("1234"), role="user")
]

db.add_all(users)
db.commit()

# refresh เพื่อดึง id
for user in users:
    db.refresh(user)
    print(f"User {user.username} ID = {user.id}")

# ---------------- CATEGORIES ----------------
categories = [
    models.Category(name="อาหารจานหลัก"),
    models.Category(name="เครื่องดื่ม"),
    models.Category(name="ของหวาน")
]

db.add_all(categories)
db.commit()

# ---------------- CUSTOMERS ----------------
customers = [
    models.Customer(name="สมชาย ใจดี", phone="0891234561", address="กรุงเทพ"),
    models.Customer(name="สมหญิง แสนดี", phone="0812345672", address="นนทบุรี"),
    models.Customer(name="วิชัย เก่งมาก", phone="0862345673", address="ปทุมธานี"),
    models.Customer(name="กานต์ สายกิน", phone="0953456784", address="เชียงใหม่"),
    models.Customer(name="ณัฐพล คนเก่ง", phone="0824567895", address="กรุงเทพ")
]

db.add_all(customers)
db.commit()

# ---------------- MENUS ----------------
menus = [
    models.Menu(name="พิซซ่า", description="พิซซ่าชีส", price=199, category_id=1),
    models.Menu(name="เบอร์เกอร์", description="เบอร์เกอร์เนื้อ", price=129, category_id=1),
    models.Menu(name="ข้าวผัดหมู", description="ข้าวผัดหมูสูตรร้าน", price=79, category_id=1),
    models.Menu(name="โค้ก", description="เครื่องดื่มเย็น", price=35, category_id=2),
    models.Menu(name="ไอศกรีม", description="ไอศกรีมวานิลลา", price=59, category_id=3)
]

db.add_all(menus)
db.commit()

# ---------------- ORDERS ----------------
orders = []

for day in range(3):  # 3 วัน
    for i in range(10):  # วันละ 10 ออเดอร์
        order = models.Order(
            customer_id=random.randint(1, 5),
            total_price=random.randint(50, 500),
            created_at=datetime.now() - timedelta(days=day)
        )
        orders.append(order)

db.add_all(orders)
db.commit()

print("Seed Data สำเร็จ")
print("👤 Users:", len(users))
print("👤 Customers:", len(customers))
print("🍜 Menu:", len(menus))
print("📦 Orders:", len(orders))