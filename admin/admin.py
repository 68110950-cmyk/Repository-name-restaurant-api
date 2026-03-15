from sqladmin import ModelView
import models
from auth import hash_password


class UserAdmin(ModelView, model=models.User):
    name = "ผู้ใช้"
    name_plural = "ผู้ใช้ทั้งหมด"

    column_list = [
        models.User.id,
        models.User.username,
        models.User.role
    ]

    column_searchable_list = [
        models.User.username
    ]

    column_sortable_list = [
        models.User.id,
        models.User.username
    ]

    form_columns = [
        models.User.username,
        models.User.password,
        models.User.role
    ]

    async def on_model_change(self, data, model, is_created, request):
        if "password" in data and data["password"]:
            model.password = hash_password(data["password"])


class CustomerAdmin(ModelView, model=models.Customer):
    name = "ลูกค้า"
    name_plural = "ข้อมูลลูกค้า"

    column_list = [
        models.Customer.id,
        models.Customer.name,
        models.Customer.phone,
        models.Customer.address
    ]

    column_searchable_list = [
        models.Customer.name,
        models.Customer.phone
    ]

    column_sortable_list = [
        models.Customer.id,
        models.Customer.name
    ]


class CategoryAdmin(ModelView, model=models.Category):
    name = "หมวดหมู่"
    name_plural = "หมวดหมู่เมนู"

    column_list = [
        models.Category.id,
        models.Category.name
    ]

    column_searchable_list = [
        models.Category.name
    ]

    column_sortable_list = [
        models.Category.id,
        models.Category.name
    ]


class MenuAdmin(ModelView, model=models.Menu):
    name = "เมนูอาหาร"
    name_plural = "รายการเมนู"

    column_list = [
        models.Menu.id,
        models.Menu.name,
        models.Menu.description,
        models.Menu.price,
        models.Menu.category_id
    ]

    column_searchable_list = [
        models.Menu.name,
        models.Menu.description
    ]

    column_sortable_list = [
        models.Menu.id,
        models.Menu.name,
        models.Menu.price,
        models.Menu.category_id  
    ]


class OrderAdmin(ModelView, model=models.Order):
    name = "ออเดอร์"
    name_plural = "รายการสั่งอาหาร"

    column_list = [
        models.Order.id,
        models.Order.customer_id,
        models.Order.total_price,
        models.Order.created_at
    ]

    column_searchable_list = [
        models.Order.customer_id
    ]

    column_sortable_list = [
        models.Order.id,
        models.Order.total_price,
        models.Order.created_at
    ]