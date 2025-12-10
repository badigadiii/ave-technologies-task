from typing import Annotated
from fastapi import APIRouter
from fastapi.params import Depends

from app.contacts.redis_service import get_contacts_redis_service, ContactsRedisService
from app.contacts.schemas import ContactCreate, ContactUpdate, ContactResponse

router = APIRouter()


@router.get("/{phone}", response_model=ContactResponse)
async def get_contact(
    phone: str,
    contacts_service: Annotated[
        ContactsRedisService, Depends(get_contacts_redis_service)
    ],
):
    return await contacts_service.get_contact(phone)


@router.post("", response_model=ContactResponse, status_code=201)
async def create_contact(
    contact: ContactCreate,
    contacts_service: Annotated[
        ContactsRedisService, Depends(get_contacts_redis_service)
    ],
):
    return await contacts_service.create_contact(contact)


@router.patch("", response_model=ContactResponse)
async def update_contact(
    contact: ContactUpdate,
    contacts_service: Annotated[
        ContactsRedisService, Depends(get_contacts_redis_service)
    ],
):
    return await contacts_service.update_contact(contact)


@router.delete("/{phone}", status_code=204)
async def delete_contact(
    phone: str,
    contacts_service: Annotated[
        ContactsRedisService, Depends(get_contacts_redis_service)
    ],
):
    await contacts_service.delete_contact(phone)
    return None
