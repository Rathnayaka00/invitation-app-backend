import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # Add this import
from app.routes.user_routes import router as user_router
from app.routes.admin_routes import router as admin_router

app = FastAPI(title="User Management API", description="API with admin authentication")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your frontend domain
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(user_router)
app.include_router(admin_router)