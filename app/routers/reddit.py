from fastapi import APIRouter

router = APIRouter(prefix="/reddit", tags=["Reddit"])

@router.get("/ping")
def ping():
    return {"message": "reddit router working"}
