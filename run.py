"""
Application entry point
"""
import uvicorn
from app.core.config import settings
from app.utils.logging import setup_logging

if __name__ == "__main__":
    # Setup logging
    setup_logging(level=settings.log_level, log_file=settings.log_file)
    
    # Run server
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload,
        log_level=settings.log_level.lower()
    )

