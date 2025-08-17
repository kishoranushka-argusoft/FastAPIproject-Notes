from fastapi import FastAPI, APIRouter

order_router = APIRouter(
    prefix="/order",
    tags=['order']
)


@order_router.get("/")
def read_orders():
    return ("order received!")