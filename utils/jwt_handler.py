from fastapi import HTTPException
import jwt
from datetime import datetime, timedelta

SECRET_KEY = "Mic5ua58q-UHAXj1k-tvAWasSjv_Ceyv1aRluQJsDHo"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_HOURS = 5



def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=ACCESS_TOKEN_EXPIRE_HOURS)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
