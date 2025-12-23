"""
Command-line interface for the restaurant application
"""
import argparse
import sys
import uvicorn
from app.core.config import settings


def run_server():
    """Run the development server"""
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload
    )


def init_database():
    """Initialize the database"""
    from app.db import init_db
    print("Initializing database...")
    init_db()
    print("Database initialized successfully!")


def show_version():
    """Show application version"""
    from app import __version__
    print(f"Crispy Nation v{__version__}")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Crispy Nation Restaurant Application",
        prog="crispy-nation"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Server command
    server_parser = subparsers.add_parser("serve", help="Run the development server")
    server_parser.add_argument("--host", default=settings.host, help="Host to bind to")
    server_parser.add_argument("--port", type=int, default=settings.port, help="Port to bind to")
    server_parser.add_argument("--reload", action="store_true", default=settings.reload, help="Enable auto-reload")
    
    # Database command
    db_parser = subparsers.add_parser("init-db", help="Initialize the database")
    
    # Version command
    version_parser = subparsers.add_parser("version", help="Show version information")
    
    args = parser.parse_args()
    
    if args.command == "serve":
        # Override settings if provided
        if hasattr(args, 'host'):
            settings.host = args.host
        if hasattr(args, 'port'):
            settings.port = args.port
        if hasattr(args, 'reload'):
            settings.reload = args.reload
        run_server()
    elif args.command == "init-db":
        init_database()
    elif args.command == "version":
        show_version()
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
