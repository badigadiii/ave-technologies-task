import json
from datetime import datetime, timezone
from redis import asyncio as aioredis

from app.contacts.schemas import ContactCreate, ContactUpdate


class ContactsRedisRepository:
    def __init__(self, redis: aioredis.Redis):
        self.redis = redis

    @staticmethod
    def _key(phone: str) -> str:
        return f"contact:{phone}"

    async def get_contact(self, phone: str) -> dict | None:
        data = await self.redis.get(self._key(phone))
        return json.loads(data) if data else None

    async def create_contact(self, contact: ContactCreate) -> dict:
        key = self._key(contact.phone)
        data = {
            "phone": contact.phone,
            "address": contact.address,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        await self.redis.set(key, json.dumps(data))
        return data

    async def update_contact(self, contact: ContactUpdate) -> dict | None:
        existing = await self.get_contact(contact.phone)
        if not existing:
            return None

        existing["address"] = contact.address
        await self.redis.set(self._key(contact.phone), json.dumps(existing))
        return existing

    async def delete_contact(self, phone: str) -> bool:
        deleted = await self.redis.delete(self._key(phone))
        return deleted == 1
