from django.contrib.auth.base_user import BaseUserManager

class UserManager(BaseUserManager):
    use_in_migrations = True
    def create_user(self, identifier, password=None, **extra_fields):
        if not identifier:
            raise ValueError("У пользователя должен быть email или номер телефона")
        user = self.model(identifier=identifier, **extra_fields)
        user.set_password(password)
        user.create_activation_code()
        # user.full_clean()
        user.save(using=self._db)
        return user
    
    def create_superuser(self, identifier, password=None, **extra_fields):
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(identifier, password, **extra_fields)
    
