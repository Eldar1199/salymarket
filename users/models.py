from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from .validators import clean_identifier
from .manager import UserManager
from django.utils.crypto import get_random_string

class User(AbstractBaseUser, PermissionsMixin):
    identifier = models.CharField(verbose_name='Email или номер телефона',
                                max_length=255,
                                unique=True,
                                null=False,
                                blank=False,
                                validators=[clean_identifier]
                                )
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    activation_code = models.CharField(max_length=30, blank=True)

    objects = UserManager()

    USERNAME_FIELD = 'identifier'
    REQUIRED_FIELDS = []

    def create_activation_code(self):
        code = get_random_string(length=30, allowed_chars='qwerty0123456789')
        self.activation_code = code


    def __str__(self) -> str:
        return self.identifier
    
    


