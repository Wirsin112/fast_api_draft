from fastapi import APIRouter

test_router = APIRouter(prefix="/test", tags=["test"])


@test_router.get("/hi")
async def say_hi():
    return {"msg": "hi"}
