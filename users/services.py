from django.contrib.auth import get_user_model
from django.db import transaction
from .validators.validates_identifier import detect_identifier_type
from profilee.models import Profilee
from .utils_user import send_text, send_activation_code_by_mail, send_activation_code_by_phone, send_recovery_code_by_email, send_recovery_code_by_phone
from salymarket.tasks import send_activation_code_by_email

User = get_user_model()


def create_user_api(identifier, password):
    if User.objects.filter(identifier=identifier).exists():
        return 400, {'message': 'Пользователь с такими данными уже существует'}
    methood = detect_identifier_type(identifier=identifier)
    if methood == 'unknown':
        return 400, {'message': 'Неверные данные'}
    with transaction.atomic():
        user = User.objects.create_user(identifier, password)
        try:
            if methood == 'email':
                send_activation_code_by_email(identifier=identifier, activation_code=user.activation_code)
            if methood == 'phone':
                send_activation_code_by_phone(identifier=identifier, activation_code=user.activation_code)
        except Exception as e:
            raise ValueError('Не удалось отправить код активации')
        user.send_method = methood
    msg = send_text(user)
    return msg



def activate_user_api(identifier, activation_code):
    user = User.objects.filter(identifier=identifier, 
                            activation_code=activation_code).first()
    if not user:
        return {'message': 'Пользователь не найден'}
    Profilee.objects.create(user=user)
    user.is_active = True
    user.activation_code = ''
    user.save()
    return {'message': 'Создан аккаунт'}



def send_recovery_code_api(identifier):
    user = User.objects.filter(identifier=identifier).first()
    method = detect_identifier_type(identifier=identifier)
    if not user:
        return {'message': 'Пользователь не найден'}
    user.create_activation_code()
    user.save()
    if method == 'email':
        send_recovery_code_by_email(user, user.activation_code)
    elif method == 'phone':
        send_recovery_code_by_phone(user, user.activation_code)
    user.send_method = method
    msg = send_text(user)
    return msg


def change_password_by_code_api(data):
    user = User.objects.filter(identifier=data.identifier, activation_code=data.activation_code).first()
    if user:
        user.set_password(data.password)
        user.activation_code = ''
        user.save()
        return {"message": "Пароль успешно изменен"}
    return {'message': 'Пользователь не найден'}


def change_password_old_api(data):
    user = User.objects.filter(identifier=data.identifier).first()
    if user:
        if user.check_password(data.old_password):
            user.set_password(data.password)
            user.save()
            return {"message": "Пароль успешно изменен"}
        return {'message': 'Неверный пароль'}
    return {'message': 'Пользователь не найден'}
