from redis.asyncio import Redis
from uuid import UUID


class RefreshTokenRepository:

    def __init__(self, redis: Redis):
        self.redis = redis

    async def save(self, token: str, email: str, ttl_seconds: int):
        key = f"refresh:{token}"
        # id = str(user_id)
        await self.redis.set(key, email, ttl_seconds)

    async def get_user_id(self, token: str):
        key = f"refresh:{token}"
        value = await self.redis.get(key)
        return value if value else None

    async def delete(self, token: str):
        key = f"refresh:{token}"
        await self.redis.delete(key)
