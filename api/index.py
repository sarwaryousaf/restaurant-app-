"""
Vercel Serverless Function Entry Point
This file is required for Vercel deployment
"""
from app.main import app

# Vercel expects the ASGI app to be named 'app'
# This is already done in app.main, but we re-export it here for clarity
__all__ = ["app"]
