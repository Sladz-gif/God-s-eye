from fastapi import Header, HTTPException, status
from app.core.config import API_KEY


async def api_key_auth(x_api_key: str | None = Header(default=None, convert_underscores=False)):
    if x_api_key is None or x_api_key != API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
    return True

