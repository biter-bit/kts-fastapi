from sqlalchemy import select, func, update, and_
from sqlalchemy.exc import IntegrityError
from exceptions.product_error import NotDelProductError

from models import Product


class ProductDB:

    @staticmethod
    async def count_products(session, product_id: int) -> int:
        """Получить кол-во продуктов по id"""
        query = (
            select(func.count(Product)).where(Product.id == product_id).with_for_update()
        )
        result = await session.execute(query)
        product_count = result.scalar_one() # result.scalar(), result.scalar_one_or_none(), result.scalars().all(), result.scalars().first(), result.scalars()
        return product_count

    @staticmethod
    async def del_products(session, product_id: int, count: int) -> bool:
        """Удалить кол-во продуктов по id"""
        stmt = (
            update(Product)
            .filter(and_(Product.id == product_id, Product.count >= count))
            .values(count=Product.count - count)
        )
        result = await session.execute(stmt)
        if result.rowcount > 0:
            return True
        return False