from ninja import Schema
from typing import Optional
from datetime import date



class ProfileSchema(Schema):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    birthdate: date = None
    user_id: int


class ProfileSchemaIn(ProfileSchema):
    pass

class ProfileSchemaOut(ProfileSchema):
    id: int
