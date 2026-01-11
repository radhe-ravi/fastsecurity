from fastapi import APIRouter, Depends, status
from uuid import UUID
from utils.deps import get_auth_service
from schema.user_schema import (
    LoginRequest,
    LoginResponse,
    RegisterRequest,
    RegisterResponse,
    DeleteResponse,
    TokenResponse,
    RefeshTokenResponse,
    UserDetailsResponse,
    LogoutResponse,
    LogoutRequest,
    PasswordValidator,
)

router = APIRouter(prefix="/auth", tags=["v1"])


@router.post(
    "/register", response_model=RegisterResponse, status_code=status.HTTP_201_CREATED
)
async def register(data: RegisterRequest, auth_service=Depends(get_auth_service)):
    register_user = await auth_service.register(
        user_name=data.user_name, email=data.email, password=data.password
    )
    print(register_user)
    return register_user


@router.post(
    "/login", response_model=LoginResponse, status_code=status.HTTP_202_ACCEPTED
)
async def login(payload: LoginRequest, auth_service=Depends(get_auth_service)):
    access_token, refresh_token = await auth_service.login(
        payload.email, payload.password
    )
    return LoginResponse(access_token=access_token, refresh_token=refresh_token)


@router.patch(
    "/delete/{user_id}", response_model=DeleteResponse, status_code=status.HTTP_200_OK
)
async def delete(user_id: UUID, auth_service=Depends(get_auth_service)):
    status = await auth_service.delete(user_id)
    return DeleteResponse(is_active=status)


@router.get(
    "/token/refresh",
    response_model=RefeshTokenResponse,
    status_code=status.HTTP_201_CREATED,
)
async def refresh(token: str, auth_service=Depends(get_auth_service)):
    new_token = await auth_service.refresh(token)
    print(new_token)
    return RefeshTokenResponse(access_token=new_token)


@router.get("/me", response_model=UserDetailsResponse, status_code=status.HTTP_200_OK)
async def profile(token: str, auth_service=Depends(get_auth_service)):
    user_details = await auth_service.get_user_details(token)
    return user_details


@router.post("/logout", response_model=LogoutResponse, status_code=status.HTTP_200_OK)
async def logout(payload: LogoutRequest, auth_service=Depends(get_auth_service)):
    details = await auth_service.get_user_details(payload.access_token)
    print(details)
    await auth_service.logout(payload.refresh_token, details.email)
    return {"msg": "Successfully logged out"}


@router.post("/update-password")
async def update_password(
    pyload: PasswordValidator, auth_service=Depends(get_auth_service)
):
    # TODO
    pass


async def forgot_password():
    # TODO
    pass
