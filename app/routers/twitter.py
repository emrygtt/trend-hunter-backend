from fastapi import APIRouter

router = APIRouter(prefix="/twitter", tags=["Twitter"])

@router.get("/ping")
def ping():
    return {"message": "twitter router working"}
