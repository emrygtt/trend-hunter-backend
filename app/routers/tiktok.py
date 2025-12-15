from fastapi import APIRouter

router = APIRouter(prefix="/tiktok", tags=["TikTok"])

@router.get("/ping")
def ping():
    return {"message": "tiktok router working"}
