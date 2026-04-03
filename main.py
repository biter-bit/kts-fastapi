import fastapi
from routes import product_router

app = fastapi.FastAPI()
app.include_router(product_router, prefix="/products")
