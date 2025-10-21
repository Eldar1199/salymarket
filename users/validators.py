from phonenumbers import parse as parse_phone_number, is_valid_number
from phonenumbers import NumberParseException
from django.core.exceptions import ValidationError
from django.core.validators import validate_email

def validate_phone_number(value):
    try:         
        parsed_number = parse_phone_number(value, "KG")
    except NumberParseException as e:
        raise ValidationError(f'Неверный формат телефона: {e}')
    if not is_valid_number(parsed_number):
        raise ValidationError('Неверный формат телефона')

def clean_identifier(value):
    try:
        validate_email(value)
    except:
        validate_phone_number(value)
