
from fastapi import Request, HTTPException, status, Depends
from fastapi.responses import RedirectResponse
from app.core.config import settings
import secrets

def get_current_admin(request: Request):
    """
    Dependency to verify admin session via cookie.
    """
    token = request.cookies.get("admin_token")
    if not token or token != settings.secret_key:
        # If API call, return 401
        if request.url.path.startswith("/api"):
             raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Not authenticated"
            )
        # If Page load, this might be handled by middleware or the route itself,
        # but for dependency usage we prefer raising Exception.
        # However, for HTML endpoints using this dependency might be tricky 
        # if we want to redirect.
        # So we usually use this for APIs.
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )
    return True

def verify_credentials(username, password):
    # Constant time comparison
    is_user_ok = secrets.compare_digest(username, settings.admin_username)
    is_pass_ok = secrets.compare_digest(password, settings.admin_password)
    return is_user_ok and is_pass_ok
