from fastapi import APIRouter, Depends
from typing import Annotated
from services.product import ProductService
from services.reserve import ReservationService
from schemes.reserve_products import ReserveProductsInput, ReserveProductsOutput

product_router = APIRouter()

@product_router.post("/reserve", response_model=ReserveProductsOutput)
async def reserve_products(
        product_service: Annotated[ProductService, Depends()],
        data: ReserveProductsInput,
):
    return await product_service.reserve(data.product_id, data.quantity)

@product_router.get("/reserve/status/{reservation_id}")
async def get_status_reserve(
        reserve_service: Annotated[ReservationService, Depends()],
        reservation_id: int
):
    return await reserve_service.get_status_reservation(reservation_id)