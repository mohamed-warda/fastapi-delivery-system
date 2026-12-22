from fastapi import Depends, HTTPException, status
from fastapi.security.oauth2 import OAuth2PasswordBearer
from typing import Annotated
from config import security_settings
from api.schemas.seller_dtos import SellerRead
from uuid import UUID, uuid4
from datetime import datetime, timedelta, timezone
import jwt
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/seller/login")

OAuth2Token = Annotated[str,Depends(oauth2_scheme)]



def generate_token(seller:SellerRead)->dict[str, str]:
    token = jwt.encode(
        payload={
            "user": {
                "name": seller.name,
                'email': seller.email,
                'id':str(seller.id)
            },
            "jti": str(uuid4()),
            "exp": datetime.now(timezone.utc) + timedelta(hours=security_settings.JWT_EXPIRE_IN_HOURS),
        },
        algorithm=security_settings.JWT_ALGORITHM,
        key=security_settings.JWT_SECRET,
    )
    return {
        'access_token': token,
        'token_type': 'bearer',
    }

def decode_token(token:str)->dict[str, str] | None:
    try:
        return jwt.decode(
            jwt=token,
            key=security_settings.JWT_SECRET,
            algorithms=[security_settings.JWT_ALGORITHM],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Token expired",
                            headers={"WWW-Authenticate": "Bearer"})
    except jwt.PyJWTError:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token",
                            headers={"WWW-Authenticate": "Bearer"})