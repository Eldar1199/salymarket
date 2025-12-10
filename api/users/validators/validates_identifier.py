from phonenumbers import parse as parse_phone_number, is_valid_number
from phonenumbers import NumberParseException
from django.core.validators import validate_email
import re
from django.contrib.auth import get_user_model

User = get_user_model()


def validate_phone_number(value):
    try:         
        parsed_number = parse_phone_number(value, "KG")
    except NumberParseException as e:
        raise ValueError(f'Неверный формат телефона: {e}')
    if not is_valid_number(parsed_number):
        raise ValueError('Неверный формат телефона')

def clean_identifier(value):
    try:
        validate_email(value) # Проблема с +996703232322@ (Неверный формат)
    except:
        validate_phone_number(value)


def detect_identifier_type(identifier):
    try:
        if '@' in identifier:
            return 'email'
        elif re.match(r"^\+?\d{9,15}$", identifier):
            return 'phone'
        else:
            return 'unknown'
    except Exception as e:
        return {'message': e}
    

# def get_identifier(identifier):
#     user = User.objects.filter(identifier=identifier).first()
#     return user