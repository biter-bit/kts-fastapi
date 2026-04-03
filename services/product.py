from fastapi.openapi.utils import status_code_ranges

from db import async_session
from directories.product_db import ProductDB
from directories.reserve_db import ReservationDB
from dataclasses import dataclass
from fastapi.exceptions import HTTPException
from fastapi import status
from sqlalchemy.ext.asyncio import AsyncSessionTransaction, AsyncSession
from schemes.reserve_products import ReserveProductsOutput

@dataclass
class ProductService:
    prodict_db: ProductDB = ProductDB()
    reservation_db: ReservationDB = ReservationDB()
    async def reserve(self, product_id: int, quantity: int):
        async with async_session() as session:
            async with session.begin():
                status_del_products = await self.prodict_db.del_products(session, product_id, quantity)
                if status_del_products:
                    reservation_id= await self.reservation_db.add_reservation(session, product_id, quantity)
                    return ReserveProductsOutput(
                        status="success",
                        message="Reservation completed successfully.",
                        reservation_id=reservation_id
                    )
                else:
                    raise HTTPException(status_code=409, detail="There are not enough products in stock")