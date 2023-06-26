from pydantic import BaseModel
from typing import Any


class CreateNewTabchi(BaseModel):
    type: str
    price: int
    part: str | int

class WorkWithBot(BaseModel):

    part: str | int

class OnlySetPart(BaseModel):
    part: str | int

class PartPhoneType(BaseModel):
    part: str | int
    phone_number: str | int
    type: str

class GroupToGroup(PartPhoneType, BaseModel):
    first_group: Any
    second_group: Any

