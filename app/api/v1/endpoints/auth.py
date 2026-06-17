from fastapi import APIRouter

from app.core.security import create_access_token
from app.schemas.auth import LoginRequest, TokenResponse

router = APIRouter()


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest) -> TokenResponse:
    return TokenResponse(access_token=create_access_token(payload.email), refresh_token="local-refresh-token")


@router.get("/me")
def me() -> dict[str, str]:
    return {"id": "user-1", "email": "admin@example.com", "name": "Admin", "role": "运营主管"}
