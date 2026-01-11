from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.users import User
from uuid import UUID
from core.exceptions import UserNotFoundException


class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_user_by_email(self, email: str) -> User | None:
        user = await self.db.execute(select(User).where(User.email == email))
        print(user)
        return user.scalar_one_or_none()

    async def insert_user(self, user_name: str, email: str, password: str):
        user_details = User(
            user_name=user_name,
            email=email,
            password=password,
            is_active=True,
        )
        self.db.add(user_details)
        await self.db.commit()
        await self.db.refresh(user_details)
        return user_details

    async def get_user_by_id(self, user_id: UUID):
        print("USerid passing from call  ", user_id)
        user = await self.db.execute(select(User).where(User.id == user_id))
        return user.scalar_one_or_none()

    async def delete_user_by_id(self, user_id: UUID):
        query = select(User).where(User.id == user_id)
        user = await self.db.execute(query)
        user = user.scalar_one_or_none()
        if not user:
            raise UserNotFoundException
        user.is_active = False
        await self.db.commit()
        await self.db.refresh(user)
        return user
