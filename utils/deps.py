from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from redis.asyncio import Redis
from db.session import get_db
from db.redis import get_redis
from repository.user_repository import UserRepository
from repository.refresh_token_repository import RefreshTokenRepository
from services.auth_service import AuthService


def get_auth_service(
    db: AsyncSession = Depends(get_db), redis: Redis = Depends(get_redis)
):
    return AuthService(UserRepository(db), RefreshTokenRepository(redis))
