from directories.reserve_db import ReservationDB
from db import async_session

class ReservationService:
    reservation_db: ReservationDB = ReservationDB()
    async def get_status_reservation(self, reservation_id: int):
        async with async_session() as session:
            reservation = await self.reservation_db.get_status_reservation(session, reservation_id)
            if reservation:
                return {"status": "success"}
            return {"status": "failed"}