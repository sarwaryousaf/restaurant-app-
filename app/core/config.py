"""
Configuration settings for the restaurant application
"""
from pydantic_settings import BaseSettings
from typing import Optional, List
from pathlib import Path
import os


class DatabaseSettings(BaseSettings):
    """Database-specific settings"""
    url: str = "sqlite:///./data/restaurant_v2.db"
    echo: bool = False
    pool_size: int = 5
    max_overflow: int = 10
    
    class Config:
        env_prefix = "DB_"


class Settings(BaseSettings):
    """Application settings"""
    
    # App Info
    app_name: str = "Crispy Nation"
    app_version: str = "1.0.0"
    app_description: str = "Restaurant ordering and chatbot system"
    
    # Environment
    environment: str = "development"  # development, production, testing
    debug: bool = True
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = True
    
    # CORS
    cors_origins: List[str] = ["*"]
    
    # File Paths
    # base_dir should be root (d:\resturant-app)
    # inside app/core/config.py:
    # .parent = app/core
    # .parent.parent = app
    # .parent.parent.parent = root
    base_dir: Path = Path(__file__).resolve().parent.parent.parent
    menu_file: Path = base_dir / "data" / "menu.json"
    knowledge_base_file: Path = base_dir / "data" / "restaurant_knowledge_base.json"
    
    # Database
    database_url: str = "sqlite:///./data/restaurant_v2.db"
    database_echo: bool = False
    
    # Templates and Static
    templates_dir: Path = base_dir / "templates"
    static_dir: Path = base_dir / "static"
    
    # Logging
    log_level: str = "INFO"
    log_file: Optional[str] = None
    
    # Security
    secret_key: str = "your-secret-key-change-in-production"
    admin_username: str = "admin"
    admin_password: str = "admin123"
    
    @property
    def is_development(self) -> bool:
        """Check if running in development mode"""
        return self.environment == "development"
    
    @property
    def is_production(self) -> bool:
        """Check if running in production mode"""
        return self.environment == "production"
    
    def get_database_settings(self) -> DatabaseSettings:
        """Get database settings"""
        return DatabaseSettings(
            url=self.database_url,
            echo=self.database_echo
        )
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        env_file_encoding = 'utf-8'


# Global settings instance
settings = Settings()

