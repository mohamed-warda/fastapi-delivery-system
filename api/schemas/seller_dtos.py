from pydantic import BaseModel, EmailStr
from uuid import UUID

class BaseSeller(BaseModel):
    name: str
    email: EmailStr


class SellerRead(BaseSeller):
    id: UUID
    pass

class SellerCreate(BaseSeller):
    password: str