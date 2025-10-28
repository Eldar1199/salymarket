from .models import User
from .serializers import UserSerializer, ChangePasswordSerializer, ForgotPasswordSerializer, RecoveryPasswordSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from profilee.models import Profilee

class CreateAccountView(APIView):
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        message = {
            'email': 'Код отправлен на почту',
            'phone': 'Отправлен SMS-код',
        }
        
        msg = message.get(getattr(user, 'send_method', 'unknown'), "Неизвестный способ отправки")
        return Response({'message': msg})
    

class ActivationView(APIView):
    def get(self, request, identifier, activation_code):
        user = User.objects.filter(identifier=identifier, activation_code=activation_code).first()
        if not user:
            return Response('Пользователь не найден', status=400)
        Profilee.objects.create(user_id=user.id)
        user.is_active = True
        user.activation_code = ''
        user.save()
        return Response('Аккаунт успешно активирован', status=200)



class ChangePasswordAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    

class ForgotPasswordAPIView(APIView):
    def post(self, request):
        serializer = ForgotPasswordSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        message = {
            'email': 'Код отправлен на почту',
            'phone': 'Отправлен SMS-код',
        }
        msg = message.get(getattr(user, 'send_method', 'unknown'), 'Неизвестный способ отправки')
        return Response({'message': msg})
    

class RecoveryPasswordAPIView(APIView):
    def post(self, request):
        serializer = RecoveryPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)
        access = refresh.access_token
        return Response({'refresh': str(refresh),
                         'access:': str(access),
                         'message': 'Пароль успешно обновлен'})