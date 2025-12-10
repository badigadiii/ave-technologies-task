from fastapi import APIRouter

from app.contacts.schemas import ContactCreate

router = APIRouter()


@router.get("/{phone}")
async def get_contact(phone: str):
    pass

@router.post("")
async def create_contact(contact: ContactCreate):
    pass


@router.post("")
async def create_contact(contact: Con):
    pass
