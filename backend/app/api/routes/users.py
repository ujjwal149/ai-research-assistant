from fastapi import APIRouter, status

from app.schemas.user import UserCreate


router = APIRouter()

@router.post(
    "/users",
    status_code=status.HTTP_201_CREATED,
    tags=["Users"]
)


async def create_user(user: UserCreate):

    return{
        "message": "User created successfully",
        "user": user
    }