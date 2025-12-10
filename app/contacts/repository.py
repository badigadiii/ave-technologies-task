from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .schemas import ContactCreate, ContactUpdate
from .. import Contacts


class ContactsRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_contact(self, phone: str) -> Contacts | None:
        stmt = select(Contacts).where(Contacts.phone == phone)
        result = await self.db.execute(stmt)

        return result.scalar()

    async def create_contact(self, contact: ContactCreate) -> Contacts:
        obj = Contacts(phone=contact.phone, address=contact.address)
        self.db.add(obj)
        await self.db.commit()
        await self.db.refresh(obj)
        return obj

    async def update_contact(self, contact: ContactUpdate) -> Contacts | None:
        obj = await self.get_contact(contact.phone)

        if not obj:
            return None

        obj.address = contact.address

        await self.db.commit()
        await self.db.refresh(obj)

        return obj

    async def delete_contact(self, phone: str) -> bool:
        obj = await self.get_contact(phone)

        if not obj:
            return False

        await self.db.delete(obj)
        await self.db.commit()
        return True
