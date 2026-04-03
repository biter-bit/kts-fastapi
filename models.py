from tabnanny import check

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import ForeignKey, DateTime, func
import datetime

class Base(DeclarativeBase):
    pass

class Product(Base):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    count: Mapped[int] = mapped_column(default=0)

    updated_at = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )
    created_at: Mapped[datetime.datetime] = mapped_column(server_default=func.now())

class Reservation(Base):
    __tablename__ = "reservation"

    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    count: Mapped[int]

    updated_at = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )
    created_at: Mapped[datetime.datetime] = mapped_column(server_default=func.now())

