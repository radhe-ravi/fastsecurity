from repository.user_repository import UserRepository
from repository.refresh_token_repository import RefreshTokenRepository
from core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    get_sub_from_token,
)
from core.exceptions import (
    InvalidCredentialsException,
    UserAlreadyExistsExpetions,
    UserNotFoundException,
    InvalidTokenException,
)
from uuid import UUID

REFRESH_TTL = 60 * 60 * 24 * 30


class AuthService:
    def __init__(
        self,
        user_repo: UserRepository,
        refresh_token_repository: RefreshTokenRepository,
    ):
        self.user_repo = user_repo
        self.refresh_token_repository = refresh_token_repository

    async def register(self, user_name: str, email: str, password: str):
        user = await self.user_repo.get_user_by_email(email=email)
        if user:
            raise UserAlreadyExistsExpetions

        data = await self.user_repo.insert_user(
            user_name, email, hash_password(password)
        )
        return data

    async def login(self, email: str, pasword: str):
        user = await self.user_repo.get_user_by_email(email=email)
        if not user or not verify_password(pasword, user.password):
            raise InvalidCredentialsException
        if not user.is_active:
            raise UserNotFoundException

        access_token = create_access_token(user.email)
        refresh_token = create_refresh_token()
        await self.refresh_token_repository.save(
            token=refresh_token, email=user.email, ttl_seconds=REFRESH_TTL
        )

        return access_token, refresh_token

    async def delete(self, user_id: UUID):
        try:
            user = await self.user_repo.delete_user_by_id(user_id)
            return user.is_active
        except ValueError as error:
            raise UserNotFoundException

    async def refresh(self, token: str):
        email = await self.refresh_token_repository.get_user_id(token=token)
        if not email:
            raise TokenRevokedException
        user_details = self.user_repo.get_user_by_email(email=email)
        if not user_details or user_details.is_active:
            raise UserNotFoundException
        token = create_access_token(email)
        return token

    async def get_user_details(self, token: str):
        print(token, "--------------------> inside get user details fn")
        user_email = get_sub_from_token(token=token)
        print(user_email, "--------------------> inside get user details fn Email")
        user = await self.user_repo.get_user_by_email(user_email)
        return user

    async def logout(self, refresh_token: str, email: str):
        stored_user_id = await self.refresh_token_repository.get_user_id(
            f"refresh:{refresh_token}"
        )
        if stored_user_id is None:
            # token already deleted → treat as success
            return

        stored_user_id = stored_user_id.decode()
        if stored_user_id != email:
            raise InvalidTokenException

        await self.refresh_token_repository.delete(f"refresh:{refresh_token}")
