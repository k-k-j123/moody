from fastapi import APIRouter, Depends
from moody.dependencies import get_current_user
from moody.models import User
from moody.schemas import UserRead

router = APIRouter(prefix="/api/users",tags = ["users"])

@router.get("/me",response_model=UserRead)
def get_current_user_profile(user : User = Depends(get_current_user)) -> User:  
    return user
