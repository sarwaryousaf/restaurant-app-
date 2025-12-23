"""
Restaurant App - Main Application Package

A professional restaurant ordering and chatbot system with database support.
"""

__version__ = "1.0.0"
__author__ = "Crispy Nation Team"
__all__ = [
    "__version__",
    "create_app",
    "settings",
]

# Import main components for easy access
from app.core.config import settings
from app.main import create_app

