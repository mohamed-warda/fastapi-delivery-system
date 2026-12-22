from sqlalchemy.orm import defer

from core.security import  generate_token,decode_token

from fastapi import HTTPException,status
from sqlalchemy import Select
from sqlalchemy.ext.asyncio import AsyncSession

from api.schemas.seller_dtos import SellerCreate, SellerRead
from database.models import Seller
from passlib.context import CryptContext

password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class SellerService:

    def __init__(self, session:AsyncSession):
        self.session = session


    async def add(self, seller_create:SellerCreate) -> Seller:
        new_seller= Seller(
        **seller_create.model_dump(exclude=['password']),
        password_hash=password_context.hash(seller_create.password)
        )
        self.session.add(new_seller)
        await self.session.commit()
        await self.session.refresh(new_seller)
        return new_seller


    async  def token(self, email:str , password:str) -> dict[str,str]:
        result =  await self.session.execute(Select(Seller).where(Seller.email == email))
        seller = result.scalar()
        if seller is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="email does not exist"
            )
        does_password_match  = password_context.verify(password, seller.password_hash)
        if not does_password_match:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="password does not match"
            )

        return generate_token(SellerRead(name=seller.name, email=seller.email, id = seller.id))




