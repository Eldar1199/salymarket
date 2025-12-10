from ninja import Schema
from typing import Optional
from pydantic.functional_validators import model_validator
from api.users.validators.validates_password import check_password_and_password_confifrm, validate_for_others_params
from api.users.validators.validates_identifier import clean_identifier
from pydantic import field_validator


class UserCreateSchemaIn(Schema):
    identifier: str
    password: str
    password_confirm: str

    @model_validator(mode='after')
    def check_passwords(self):
        password = check_password_and_password_confifrm(self.password, self.password_confirm)
        validate_for_others_params(password)
        return self
    

    @field_validator('identifier')
    def check_identifier(cls, identifier):
        clean_identifier(identifier)
        return identifier


class UserChangeOldPassword(UserCreateSchemaIn):
    old_password: str

    @model_validator(mode='after')
    def validate_old_password(self):
        if self.old_password == self.password:
            raise {'message': 'Придумайте другой пароль'}
        return self



class UserForgotPassword(UserCreateSchemaIn):
    activation_code: str



class UserGetIdentifier(Schema):
    identifier: str



class UserCreateSchemaOut(Schema):
    id: int
    identifier: str

