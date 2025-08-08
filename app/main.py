from fastapi import FastAPI
from app.routers import data_routers
from app.routers import analytics_routers

app = FastAPI(title="AI Supply Chain System")
app.include_router(data_routers.router)
app.include_router(analytics_routers.router)