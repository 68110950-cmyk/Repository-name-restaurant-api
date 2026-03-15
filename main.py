from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from sqladmin import Admin
from starlette.middleware.sessions import SessionMiddleware

from database import engine, Base
import models

from admin.admin import (
    UserAdmin,
    CustomerAdmin,
    CategoryAdmin,
    MenuAdmin,
    OrderAdmin
)

from admin_auth import AdminAuth

from api.menu_api import router as menu_router
from api.order_api import router as order_router
from api.customer_api import router as customer_router
from api.dashboard_api import router as dashoard_router
from api.login_api import router as login_router   # เพิ่ม JWT Login



app = FastAPI(
    title="ระบบจัดการร้านอาหาร"
)

# สร้าง table
Base.metadata.create_all(bind=engine)

# Session สำหรับ login admin
app.add_middleware(
    SessionMiddleware,
    secret_key="secret123"
)

# Authentication admin panel
authentication_backend = AdminAuth(secret_key="secret123")

# Admin panel
admin = Admin(
    app,
    engine,
    authentication_backend=authentication_backend
)

# เพิ่มเมนูใน admin
admin.add_view(UserAdmin)
admin.add_view(CustomerAdmin)
admin.add_view(CategoryAdmin)
admin.add_view(MenuAdmin)
admin.add_view(OrderAdmin)

# API Routes
app.include_router(menu_router)
app.include_router(order_router)
app.include_router(customer_router)
app.include_router(dashoard_router)
app.include_router(login_router, prefix="/api")   # เพิ่ม JWT API

@app.get("/")
def home():
    return {
        "message": "ยินดีต้อนรับสู่ระบบจัดการร้านอาหาร"
    }