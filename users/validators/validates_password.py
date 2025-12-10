import re
from django.contrib.auth import get_user_model

User = get_user_model()

def check_password_and_password_confifrm(password: str, password_confirm: str):
    if password != password_confirm:
        raise ValueError('Пароли не совпадают')
    return password


def validate_for_others_params(value):
    if len(value) < 8:
        raise ValueError('Пароль должен быть минимум 8 символов')
    
    if not re.search(r'[A-Z]', value):
        raise ValueError('Пароль должен содержать хотя быт одну заглавную бувку')
    
    if not re.search(r'[a-z]', value):
        raise ValueError('Пароль должен содержать хотя бы одну строчную букву')
    
    if not re.search(r'\d', value):
        raise ValueError('Пароль должен содержать хотя бы одну цифру')
    
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", value):
        raise ValueError('Пароль должен содержать спецсимвол')
    
    return value

