"""
Page routes (HTML pages)
"""
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(prefix="", tags=["pages"])


@app.get("/", response_class=HTMLResponse)
def read_root():
    """Serve customer UI"""
    with open("templates/customer_ui.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/dashboard", response_class=HTMLResponse)
def read_dashboard():
    """Serve dashboard"""
    with open("templates/dashboard.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/chatbot", response_class=HTMLResponse)
def read_chatbot():
    """Serve chatbot interface"""
    with open("templates/chatbot.html", "r", encoding="utf-8") as f:
        return f.read()
