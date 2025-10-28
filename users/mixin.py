from rest_framework import serializers


class PasswordValidationMixin:
    def validate_passwords(self, password, password_confirm):
        if password != password_confirm:
            raise serializers.ValidationError('Пароли не совпадают')
        return password