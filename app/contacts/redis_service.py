from fastapi import HTTPException
from redis import asyncio as aioredis

from app.contacts.redis_repository import ContactsRedisRepository
from app.contacts.schemas import ContactCreate, ContactUpdate
from app.db.redis_helper import RedisDep


class ContactsRedisService:
    def __init__(self, redis: aioredis.Redis):
        self.repo = ContactsRedisRepository(redis)

    async def get_contact(self, phone: str):
        contact = await self.repo.get_contact(phone)
        if not contact:
            raise HTTPException(404, "Contact not found")
        return contact

    async def create_contact(self, contact: ContactCreate):
        if await self.repo.get_contact(contact.phone):
            raise HTTPException(409, "Contact already exists")
        return await self.repo.create_contact(contact)

    async def update_contact(self, contact: ContactUpdate):
        updated = await self.repo.update_contact(contact)
        if not updated:
            raise HTTPException(404, "Contact not found")
        return updated

    async def delete_contact(self, phone: str):
        deleted = await self.repo.delete_contact(phone)
        if not deleted:
            raise HTTPException(404, "Contact not found")
        return {"success": True}


def get_contacts_redis_service(redis: RedisDep):
    return ContactsRedisService(redis)
