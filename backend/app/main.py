from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database import get_db
from starlette.middleware.sessions import SessionMiddleware
from app.config import settings
from app.routers.auth import router as auth_router


app = FastAPI()
app.include_router(auth_router)  

#Stores login session data in a cookie, signed with secret key to prevent tampering
app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)


# Root Endpoint
@app.get("/")
async def read_root():
    return {"Hello": "World"}

# Health Check Endpoint
@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "healthy"}

