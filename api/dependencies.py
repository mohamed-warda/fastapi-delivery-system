from typing import Annotated
from uuid import UUID
from fastapi import status,HTTPException
from fastapi import Depends

from database.models import Seller
from database.redis import is_jti_blacklisted
from database.session import get_session

from sqlalchemy.ext.asyncio import AsyncSession

from services.shipment import ShipmentService
from services.seller import SellerService

from core.security import OAuth2Token, decode_token

SessionDep = Annotated[AsyncSession, Depends(get_session)]

def get_shipment_service(session:SessionDep):
    return ShipmentService(session)
def get_seller_service(session:SessionDep):
    return SellerService(session)

def get_access_token(token:OAuth2Token)->dict[str, str]:
    data = decode_token(token)
    if data is None or is_jti_blacklisted(data["jti"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Please Login Again",
        )
    return data



async def get_logged_in_seller(session:SessionDep,token_data:Annotated[dict[str, str],Depends(get_access_token)]  )->Seller | None:
    return await session.get(Seller, UUID(token_data['user']['id']))

SellerLoggedInDep = Annotated[Seller | None,Depends(get_logged_in_seller)]


ShipmentServiceDep = Annotated[ShipmentService,Depends(get_shipment_service)]
SellerServiceServiceDep = Annotated[SellerService,Depends(get_seller_service)]

