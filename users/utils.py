from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
import re

def send_code(identifier, activation_code):
    context = {
        'text_detail': 'Восстановление',
        'identifier': identifier,
        'domain': 'http://localhost:8000',
        'activation_code': activation_code
    }
    msg_html = render_to_string('recovery.html', context)

    send_mail(
        subject='Восстановление',
        message=f'Ваш код восстановаления: {activation_code}',
        from_email='usenov1199@gmail.com',
        recipient_list=[identifier],
        html_message=msg_html,
        fail_silently=False,
    )

def send_activation_code(identifier, activation_code):
    context = {'text_detail': 'Спасибо за регистрацию',
               'identifier': identifier,
               'domain': 'http://localhost:8000',
               'activation_code': activation_code}
    

    msg_html = render_to_string('email.html', context)
    message = strip_tags(msg_html)
    
    send_mail(
        'Активация аккаунта',
        message,
        'admin@gmail.com',
        [identifier],
        html_message=msg_html,
        fail_silently=False
    )

def send_sms_code(identifier, activation_code):
    print(f'http://localhost:8000/api/v1/act/{identifier}/{activation_code}')


def detect_identifier_type(identifier):
    if '@' in identifier:
        return "email"
    elif re.match(r"^\+?\d{9,15}$", identifier):
        return 'phone'
    else:
        return 'unknown'