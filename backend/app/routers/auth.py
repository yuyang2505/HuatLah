from fastapi import APIRouter
from starlette.requests import Request

from app.oauth import oauth

router = APIRouter(tags=["auth"])  # Groups endpoints in the /docs Swagger UI

# Login Endpoint
@router.get("/login")
async def login(request: Request):
    redirect_uri = request.url_for("auth")
    return await oauth.google.authorize_redirect(request, redirect_uri)


# Callback Endpoint
@router.get("/auth")
async def auth(request: Request):
    token = await oauth.google.authorize_access_token(request)
    user = token["userinfo"]
    return user
