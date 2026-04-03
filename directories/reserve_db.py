from models import Reservation

class ReservationDB:
    async def add_reservation(self, session, product_id: int, count: int) -> int:
        reservation = Reservation(
            product_id=product_id,
            count=count
        )
        session.add(reservation)
        await session.flush()
        return reservation.id

    async def get_status_reservation(self, session, reservation_id: int):
        result = session.get(Reservation, reservation_id)
        product_count = await result.first()

        return product_count