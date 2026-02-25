from fastapi import FastAPI
from app.core.config import settings
from app.core.db import engine, Base
from app.middleware.cors import add_cors
from app.controllers.loan_controller import router as loan_router

def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME)

    # Create DB tables
    Base.metadata.create_all(bind=engine)

    # Middleware
    origins = [o.strip() for o in settings.CORS_ORIGINS.split(",")] if settings.CORS_ORIGINS else ["*"]
    add_cors(app, origins)

    # Routes
    app.include_router(loan_router)

    return app

app = create_app()