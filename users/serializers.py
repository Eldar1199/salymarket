from rest_framework import serializers
from .models import User
from django.contrib.auth import get_user_model
from .utils import send_activation_code, send_sms_code, detect_identifier_type, send_code
from django.db import transaction
from .mixin import PasswordValidationMixin


User = get_user_model()

class UserSerializer(PasswordValidationMixin, serializers.ModelSerializer):
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['identifier', 'password', 'password_confirm']


    def validate(self, data):
        self.validate_passwords(data.get('password'), data.get('password_confirm'))
        return data
    

    def create(self, validate_data):
        validate_data.pop('password_confirm')
        identifier = validate_data.get('identifier')

        method = detect_identifier_type(identifier)
        if method == 'unknown':
            raise serializers.ValidationError({'identifier': 'Некорретный формат идентификатора'})

        with transaction.atomic():
            user = User.objects.create_user(**validate_data)
            try:
                if method == 'email':
                    send_activation_code(user.identifier, user.activation_code)
                elif method == 'phone':
                    send_sms_code(user.identifier, user.activation_code)

            except Exception:
                raise serializers.ValidationError(
                    {'Activation': 'Не удалось отправить код активации'}
                )
            user.send_method = method
            return user


class ChangePasswordSerializer(PasswordValidationMixin, serializers.Serializer):
    # identifier = serializers.CharField()
    old_password = serializers.CharField()
    new_password = serializers.CharField()
    new_password_confirm = serializers.CharField()

    def validate(self, attrs):
        request = self.context.get('request')
        identifier = request.user
        # identifier = attrs.get('identifier')
        user = User.objects.filter(identifier=identifier).first()

        if not user:
            raise serializers.ValidationError('Пользователь не найден')
        
        if not user.check_password(attrs.get('old_password')):
            raise serializers.ValidationError('Неверный текущий пароль')
        
        self.validate_passwords(attrs['new_password'], attrs['new_password_confirm'])

        if attrs.get('old_password') == attrs.get('new_password'):
            raise serializers.ValidationError('Уже использовался')
        attrs['user'] = user
        return attrs
    
    def save(self, **kwargs):
        user = self.validated_data['user']
        new_password = self.validated_data['new_password']
        user.set_password(new_password)
        user.save()
        return {'message': 'Пароль успешно изменен'}
    

class ForgotPasswordSerializer(serializers.Serializer):
    identifier = serializers.CharField()

    def validate(self, attrs):
        identifier = attrs.get('identifier')
        try:
            user = User.objects.get(identifier=identifier)
        except User.DoesNotExist:
            raise serializers.ValidationError('Пользователь не найден')
        attrs['user'] = user
        return attrs


    def save(self, **kwargs):
        user = self.validated_data['user']
        user.create_activation_code()

        method = detect_identifier_type(user.identifier)
        if method == 'unknown':
            raise serializers.ValidationError('Неизвестный отправитель')
        try:
            if method == 'email':
                send_code(user.identifier, user.activation_code)
            elif method == 'phone':
                send_sms_code(user.identifier, user.activation_code)
        except Exception as e:
            raise serializers.ValidationError(
                {'Activation': f'Не удалось отправить код активации: {e}'}
            )
        user.send_method = method
        user.save()
        return user
    
class RecoveryPasswordSerializer(PasswordValidationMixin, serializers.Serializer):
    activation_code = serializers.CharField()
    new_password = serializers.CharField()
    new_password_confirm = serializers.CharField()

    def validate(self, attrs):
        activation_code = attrs.get('activation_code')
        new_password = attrs.get('new_password')
        new_password_confirm = attrs.get('new_password_confirm')

        self.validate_passwords(new_password, new_password_confirm)

        try:
            user = User.objects.get(activation_code=activation_code)
        except Exception as e:
            raise serializers.ValidationError('Неверный или просрочен код')

        attrs['user'] = user
        return attrs
    
    def save(self, **kwargs):
        user = self.validated_data.get('user')
        password = self.validated_data.get('new_password')
        user.set_password(password)
        user.activation_code = ''
        user.save()
        return user