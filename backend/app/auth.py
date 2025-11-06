# app/auth.py
import jwt
from jwt import ExpiredSignatureError, PyJWTError
from fastapi import Header, HTTPException
from app.config import settings

SUPABASE_AUDIENCE = "authenticated"  # Supabase's default audience


async def verify_token(authorization: str = Header(None)) -> str:
    """Verify Supabase JWT and return the user_id (sub claim)."""
    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header missing")

    token = authorization.replace("Bearer ", "").strip()

    try:
        payload = jwt.decode(
            token,
            settings.supabase_jwt_secret,
            algorithms=["HS256"],
            audience=SUPABASE_AUDIENCE,
        )

        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=401, detail="Invalid token: missing sub claim"
            )

        return user_id

    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except PyJWTError as e:
        raise HTTPException(status_code=401, detail=f"Invalid token: {e}")
