from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.routes.panchayats import router as panchayat_router
from src.routes.events import router as event_router
from src.routes.assistant import router as assistant_router

app = FastAPI(
    title="Udupi GoUdupi Backend",
    description="Backend API for GoUdupi",
    version="0.2.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://go-udupi.vercel.app",
        "http://localhost:3000"
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(panchayat_router)
app.include_router(event_router)
app.include_router(assistant_router)