from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags

def send_text(user):
    text = {
        'email': 'Код отправлен вам на почту',
        'phone': 'Код отправлен вам на номер'
    }
    msg = text.get(getattr(user, 'send_method', 'unknown'), 'Неизвестный способ отправки')
    return msg



def send_activation_code_by_mail(identifier, activation_code):
    context = {
        'identifier': identifier,
        'activation_code': activation_code,
        'domain': 'http://localhost:8000',
        'text_detail': 'Спасибо за регистрацию'
    }
    msg = render_to_string('email.html', context)
    message = strip_tags(msg)

    send_mail(
        subject='Активация аккаунта',
        message=message,
        html_message=msg,
        from_email=None,
        recipient_list=[identifier],
        fail_silently=False,
    )

def send_activation_code_by_phone(identifier, activation_code):
    print({'message': f'http://127.0.0.1:8000/api/users/activate/{identifier}/{activation_code}'})




def send_recovery_code_by_email(identifier, activation_code):
    context = {
        'activation_code': activation_code,
    }

    msg = render_to_string('forgot.html', context)
    message = strip_tags(msg)

    send_mail(
        subject='Восстановить',
        message=message,
        from_email=None,
        recipient_list=[identifier],
        fail_silently=False,
        html_message=msg,
    )

def send_recovery_code_by_phone(identifier, activation_code):
    print({'message': activation_code})