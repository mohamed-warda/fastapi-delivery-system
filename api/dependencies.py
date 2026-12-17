from typing import Annotated

from fastapi import Depends
from database.session import get_session

from sqlalchemy.ext.asyncio import AsyncSession

from services.shipment import ShipmentService
from services.seller import SellerService

SessionDep = Annotated[AsyncSession, Depends(get_session)]

def get_shipment_service(session:SessionDep):
    return ShipmentService(session)
def get_seller_service(session:SessionDep):
    return SellerService(session)



#ShipmentServiceDep = Annotated[ShipmentService,Depends(ShipmentService(get_session))]
ShipmentServiceDep = Annotated[ShipmentService,Depends(get_shipment_service)]
SellerServiceServiceDep = Annotated[ShipmentService,Depends(get_seller_service)]

