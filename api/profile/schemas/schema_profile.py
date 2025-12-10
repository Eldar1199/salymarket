from ninja import Schema
from typing import Optional
from datetime import date



class ProfileSchema(Schema):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    birthdate: Optional[date] = None
    user_id: int


class ProfileSchemaOut(ProfileSchema):
    id: int
