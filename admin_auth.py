from sqladmin.authentication import AuthenticationBackend
from sqlalchemy.orm import Session
from database import SessionLocal
import models
from auth import verify_password


class AdminAuth(AuthenticationBackend):

    async def login(self, request):
        form = await request.form()

        username = form.get("username")
        password = form.get("password")

        db: Session = SessionLocal()

        user = db.query(models.User).filter(
            models.User.username == username
        ).first()

        if not user:
            return False

        if not verify_password(password, user.password):
            return False

        request.session.update({"token": user.username})
        return True

    async def logout(self, request):
        request.session.clear()
        return True

    async def authenticate(self, request):
        token = request.session.get("token")

        if not token:
            return False

        return True