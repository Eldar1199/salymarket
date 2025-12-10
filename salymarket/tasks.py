from celery import shared_task
from django.core.mail import send_mail
from django.utils.html import strip_tags
from django.template.loader import render_to_string


@shared_task
def send_activation_code_by_email(identifier, activation_code):
    context = {
        "domain": "http://127.0.0.1:8000",
        "identifier": identifier,
        "activation_code": activation_code,

    }

    msg = render_to_string('email.html', context)
    message = strip_tags(msg)

    send_mail(
        subject='Активация аккаунта',
        message=message,
        from_email=None,
        recipient_list=[identifier],
        fail_silently=False,
        html_message=msg
    )