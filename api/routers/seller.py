from typing import Annotated
from core.security import  decode_token

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from api.dependencies import SellerServiceServiceDep, SellerLoggedInDep
from api.schemas.seller_dtos import SellerCreate, SellerRead
from core.security import OAuth2Token
from database.redis import add_jti_to_blacklist

router = APIRouter(
    prefix="/seller",
    tags=["Seller"],
)


@router.post("/signup",response_model=SellerRead)
async def register_seller(seller :SellerCreate, service:SellerServiceServiceDep):
    return await service.add(seller)

@router.post("/login")
async def login_seller( request_form: Annotated[OAuth2PasswordRequestForm, Depends()],
    service: SellerServiceServiceDep):
    return await service.token(request_form.username, request_form.password)


@router.get("/logout")
async def logout_seller(token: OAuth2Token):
    await add_jti_to_blacklist(token["jti"])
    return {"detail": "Successfully logged out"}


