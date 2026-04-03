from pydantic import BaseModel

class ReserveProductsInput(BaseModel):
    product_id: int
    quantity: int

class ReserveProductsOutput(BaseModel):
    status: str
    message: str
    reservation_id: int