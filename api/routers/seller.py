from fastapi import APIRouter

from api.dependencies import SellerServiceServiceDep
from api.schemas.seller_dtos import SellerCreate, SellerRead

router = APIRouter(
    prefix="/seller",
    tags=["Seller"],
)


@router.post("/signup",response_model=SellerRead)
async def register_seller(seller :SellerCreate, service:SellerServiceServiceDep):
    return await service.add(seller)
