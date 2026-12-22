from datetime import datetime
from enum import Enum
from typing import List
from uuid import UUID,uuid4
from pydantic import EmailStr
from sqlalchemy import Column
from sqlmodel import Field, SQLModel, Relationship
from sqlalchemy.dialects import postgresql

class ShipmentStatus(str, Enum):
    placed = "placed"
    in_transit = "in_transit"
    out_for_delivery = "out_for_delivery"
    delivered = "delivered"


class Shipment(SQLModel, table = True):
    __tablename__ = "shipment"

  #  id: int = Field(default=None, primary_key=True)
    id: UUID = Field(
        sa_column=Column(
            postgresql.UUID,
            default=uuid4(),
            primary_key=True
        )
    )

    content: str
    weight: float = Field(le=25)
    destination: int
    status: ShipmentStatus
    estimated_delivery: datetime
    seller_id: UUID= Field( foreign_key="seller.id")
    seller:"Seller" =Relationship(back_populates="shipments",sa_relationship_kwargs={"lazy": "selectin"})


class Seller(SQLModel, table = True):
    __tablename__ = "seller"

    id: UUID = Field(
        sa_column=Column(
            postgresql.UUID,
            default=uuid4(),
            primary_key=True
        )
    )
    name: str
    email:EmailStr
    password_hash: str

    shipments: List[Shipment] = Relationship(back_populates="seller",sa_relationship_kwargs={"lazy": "selectin"})

