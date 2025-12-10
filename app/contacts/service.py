from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.contacts.repository import ContactsRepository
from app.contacts.schemas import ContactCreate, ContactUpdate
from app.db.db_helper import DbDep


class ContactsService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.contacts_repo = ContactsRepository(db)

    async def get_contact(self, phone: str):
        contact = await self.contacts_repo.get_contact(phone)
        if not contact:
            raise HTTPException(status_code=404, detail="Contact not found")
        return contact

    async def create_contact(self, contact: ContactCreate):
        existing = await self.contacts_repo.get_contact(contact.phone)
        if existing:
            raise HTTPException(status_code=409, detail="Contact already exists")

        new_contact = await self.contacts_repo.create_contact(contact)
        return new_contact

    async def update_contact(self, contact: ContactUpdate):
        updated = await self.contacts_repo.update_contact(contact)
        if not updated:
            raise HTTPException(status_code=404, detail="Contact not found")
        return updated

    async def delete_contact(self, phone: str):
        deleted = await self.contacts_repo.delete_contact(phone)
        if not deleted:
            raise HTTPException(status_code=404, detail="Contact not found")
        return {"success": True}


def get_contacts_service(db: DbDep) -> ContactsService:
    return ContactsService(db)
