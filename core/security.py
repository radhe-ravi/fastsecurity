from passlib.context import CryptContext
import secrets
from jose import jwt
from datetime import timedelta, timezone, datetime
from core.config import settings

password_context = CryptContext(schemes=["argon2"], deprecated="auto")


def hash_password(password: str) -> str:
    return password_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_context.verify(plain_password, hashed_password)


def create_access_token(subject: str):
    payload = {"sub": subject, "exp": datetime.utcnow() + timedelta(minutes=10)}
    created_token = jwt.encode(payload, settings.jwt_secret, jwt.ALGORITHMS.HS256)
    return created_token


def get_sub_from_token(token: str):
    print(token, "------------------inside sub fns ")
    payload = jwt.decode(token, settings.jwt_secret, jwt.ALGORITHMS.HS256)
    print(f"{payload}")
    email = payload["sub"]
    return email


def create_refresh_token() -> str:
    return secrets.token_urlsafe(64)
