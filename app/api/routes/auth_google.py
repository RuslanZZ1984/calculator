from fastapi import APIRouter, HTTPException, status


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/sign-in/googleAuth")
async def google_auth():
    """
    Заглушка. Реализуем позже.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Google auth is not implemented yet",
    )