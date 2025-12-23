"""
Main FastAPI Application
"""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager


from app.core.config import settings
from app.api import api_router
from app.db import init_db, check_db_health
from app.utils.logging import setup_logging, get_logger
from app.utils.security import verify_credentials
from fastapi import Form, Response, Request
from fastapi.responses import RedirectResponse

# Setup logging
setup_logging(level=settings.log_level, log_file=settings.log_file)
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager - runs on startup and shutdown"""
    # Startup: Initialize database
    logger.info("Starting application...")
    logger.info(f"Environment: {settings.environment}")
    logger.info(f"Debug mode: {settings.debug}")
    
    try:
        logger.info("Initializing database...")
        init_db()
        logger.info("Database initialized successfully!")
        
        # Check database health
        if check_db_health():
            logger.info("Database health check passed")
        else:
            logger.warning("Database health check failed")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise
    
    yield
    
    # Shutdown: cleanup if needed
    logger.info("Shutting down application...")


def create_app() -> FastAPI:
    """Application factory"""
    
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description=settings.app_description,
        lifespan=lifespan,
        debug=settings.debug
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Mount static files
    if settings.static_dir.exists():
        app.mount("/static", StaticFiles(directory=settings.static_dir), name="static")
        logger.info(f"Mounted static files from {settings.static_dir}")
    
    # Include API routes
    app.include_router(api_router)
    logger.info("API routes registered")
    
    # Templates
    from fastapi.templating import Jinja2Templates
    templates = Jinja2Templates(directory=settings.templates_dir)

    # Health check endpoint
    @app.get("/health", tags=["health"])
    def health_check():
        """Health check endpoint"""
        db_healthy = check_db_health()
        return JSONResponse(
            status_code=200 if db_healthy else 503,
            content={
                "status": "healthy" if db_healthy else "unhealthy",
                "version": settings.app_version,
                "environment": settings.environment,
                "database": "connected" if db_healthy else "disconnected"
            }
        )
    
    # --- Auth Routes ---
    @app.get("/login", response_class=HTMLResponse, tags=["auth"])
    async def login_page(request: Request):
        return templates.TemplateResponse("login.html", {"request": request})

    @app.post("/login", response_class=HTMLResponse, tags=["auth"])
    async def login(request: Request, username: str = Form(...), password: str = Form(...)):
        if verify_credentials(username, password):
            # Redirect to dashboard
            response = RedirectResponse(url="/dashboard", status_code=303)
            # Set a simple token cookie
            response.set_cookie(key="admin_token", value=settings.secret_key, httponly=True)
            return response
        else:
            return templates.TemplateResponse("login.html", {"request": request, "error": "Invalid credentials"})

    @app.get("/logout", tags=["auth"])
    async def logout():
        response = RedirectResponse(url="/login", status_code=303)
        response.delete_cookie(key="admin_token")
        return response

    # --- Page Routes ---
    @app.get("/", response_class=HTMLResponse, tags=["pages"])
    async def read_root(request: Request):
        return templates.TemplateResponse("customer_ui.html", {"request": request})
    
    @app.get("/dashboard", response_class=HTMLResponse, tags=["pages"])
    async def read_dashboard(request: Request):
        # Check Auth
        token = request.cookies.get("admin_token")
        if not token or token != settings.secret_key:
            return RedirectResponse(url="/login")
        return templates.TemplateResponse("dashboard.html", {"request": request})
    
    @app.get("/chatbot", response_class=HTMLResponse, tags=["pages"])
    async def read_chatbot(request: Request):
        return templates.TemplateResponse("chatbot.html", {"request": request})
    
    @app.get("/test-images", response_class=HTMLResponse, tags=["pages"])
    async def test_images(request: Request):
        return templates.TemplateResponse("test_images.html", {"request": request})
    
    logger.info("Application created successfully")
    return app


# Create app instance
app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload
    )

