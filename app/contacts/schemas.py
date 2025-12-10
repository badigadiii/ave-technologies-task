from pydantic import BaseModel, ConfigDict, Field


class ContactBase(BaseModel):
    phone: str = Field(min_length=5, max_length=20)
    address: str = Field(min_length=3)


class ContactCreate(ContactBase):
    pass


class ContactUpdate(ContactBase):
    pass


class ContactResponse(ContactBase):
    model_config = ConfigDict(from_attributes=True, extra="ignore")
