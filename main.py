from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.security import OAuth2PasswordBearer
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.extension import Limiter as SlowAPILimiter

app = FastAPI()

# Rate Limiting
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, lambda request, exc: HTTPException(status_code=429, detail="Rate limit exceeded"))

# Trusted Hosts Middleware
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1", "example.com", "*.example.com"])

# OAuth2 Authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def fake_decode_token(token):
    if token == "fake-token":
        return {"sub": "user"}
    raise HTTPException(status_code=401, detail="Invalid authentication credentials")

def get_current_user(token: str = Depends(oauth2_scheme)):
    return fake_decode_token(token)

@app.get("/secure-endpoint")
@limiter.limit("5/minute")
async def secure_endpoint(request: Request, current_user: dict = Depends(get_current_user)):
    return {"message": f"Hello, {current_user['sub']}!"}

@app.post("/token")
async def login():
    return {"access_token": "fake-token", "token_type": "bearer"}