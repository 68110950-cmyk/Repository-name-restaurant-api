from database import SessionLocal, engine, Base
import models
from auth import hash_password
from datetime import datetime, timedelta
import random

Base.metadata.create_all(bind=engine)
db = SessionLocal()

admin = models.User(
    username="admin",
    password=hash_password("1234"),
    role="admin"
)

db.add(admin)
db.commit()

categories = [
    models.Category(name="อาหารจานหลัก"),
    models.Category(name="เครื่องดื่ม"),
    models.Category(name="ของหวาน")
]

db.add_all(categories)
db.commit()

customers = [
    models.Customer(name="สมชาย ใจดี", phone="0891234561", address="กรุงเทพ"),
    models.Customer(name="สมหญิง แสนดี", phone="0812345672", address="นนทบุรี"),
    models.Customer(name="วิชัย เก่งมาก", phone="0862345673", address="ปทุมธานี"),
    models.Customer(name="กานต์ สายกิน", phone="0953456784", address="เชียงใหม่"),
    models.Customer(name="ณัฐพล คนเก่ง", phone="0824567895", address="กรุงเทพ"),
    models.Customer(name="วรพล นักชิม", phone="0835678906", address="สมุทรปราการ"),
    models.Customer(name="ธนา รวยมาก", phone="0916789017", address="ชลบุรี"),
    models.Customer(name="พิมพ์ชนก สายหวาน", phone="0947890128", address="นครปฐม"),
    models.Customer(name="อาทิตย์ ใจดี", phone="0898901239", address="อยุธยา"),
    models.Customer(name="สุชาติ นักกิน", phone="0819012340", address="ลำปาง"),
    models.Customer(name="อนันต์ ชอบข้าวผัด", phone="0860123451", address="เชียงราย"),
    models.Customer(name="นที กินเก่ง", phone="0951234562", address="ขอนแก่น"),
    models.Customer(name="สุพจน์ สายแซ่บ", phone="0822345673", address="อุบลราชธานี"),
    models.Customer(name="วรัญญา น่ารัก", phone="0833456784", address="กรุงเทพ"),
    models.Customer(name="กฤษณะ ชอบต้มยำ", phone="0914567895", address="สุพรรณบุรี"),
    models.Customer(name="สุนิสา สายหวาน", phone="0945678906", address="ระยอง"),
    models.Customer(name="ธันวา สายกิน", phone="0896789017", address="ภูเก็ต"),
    models.Customer(name="ศุภชัย คนหิว", phone="0817890128", address="สงขลา"),
    models.Customer(name="ปวีณา สายชาเย็น", phone="0868901239", address="ตรัง"),
    models.Customer(name="วิภา คนรักอาหาร", phone="0959012340", address="กรุงเทพ")
]

db.add_all(customers)
db.commit()

menus = [
    models.Menu(name="พิซซ่า", description="พิซซ่าชีส", price=199, category_id=1),
    models.Menu(name="เบอร์เกอร์", description="เบอร์เกอร์เนื้อ", price=129, category_id=1),
    models.Menu(name="ข้าวผัดหมู", description="ข้าวผัดหมูสูตรร้าน", price=79, category_id=1),
    models.Menu(name="ผัดไทยกุ้ง", description="ผัดไทยกุ้งสด", price=89, category_id=1),
    models.Menu(name="สเต็กเนื้อ", description="สเต็กเนื้อซอสพริกไทยดำ", price=299, category_id=1),
    models.Menu(name="โค้ก", description="เครื่องดื่มเย็น", price=35, category_id=2),
    models.Menu(name="ชาเย็น", description="ชาไทยเย็น", price=45, category_id=2),
    models.Menu(name="กาแฟร้อน", description="กาแฟสด", price=50, category_id=2),
    models.Menu(name="ไอศกรีม", description="ไอศกรีมวานิลลา", price=59, category_id=3),
    models.Menu(name="เค้กช็อกโกแลต", description="เค้กช็อกโกแลตเข้มข้น", price=79, category_id=3)
]

db.add_all(menus)
db.commit()

orders = []

for day in range(3):  # 3 วัน
    for i in range(20):  # วันละ 20 ออเดอร์
        order = models.Order(
            customer_id=random.randint(1, 20),
            total_price=random.randint(50, 500),
            created_at=datetime.now() - timedelta(days=day)
        )
        orders.append(order)

db.add_all(orders)
db.commit()

print("Seed Data สำเร็จ")
print("👤 Customers: 20")
print("🍜 Menu: 10")
print("📦 Orders: 60")