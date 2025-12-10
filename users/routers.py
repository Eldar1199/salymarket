from api.users.schemas.schema_user import (
    UserCreateSchemaIn,
    UserGetIdentifier,
    UserForgotPassword,
    UserChangeOldPassword
)
from api.users.api_user import (
    activate_user_api,
    send_recovery_code_api,
    create_user_api,
    change_password_old_api,
    change_password_by_code_api
)
from ninja import Router
from django.contrib.auth import get_user_model

User = get_user_model()
router = Router()


@router.post('/create')
def create_user(request, data: UserCreateSchemaIn):
    try:
        msg = create_user_api(identifier=data.identifier,
                                password=data.password)
        return 200, msg
    except User.DoesNotExist:
        return 400, msg



@router.get('/activate/{identifier}/{activation_code}',
            url_name='activation')
def activate_user(request,
                  identifier: str,
                  activation_code: str):
    try:
        msg = activate_user_api(identifier, activation_code)
        return 200, msg
    except ValueError as e:
        return 400, {'message': str(e)}


@router.post('/forgot-password')
def send_recovery_code(request, data: UserGetIdentifier):
    return send_recovery_code_api(data.identifier)



@router.post("/change-password/code")
def change_password_by_code(request, data: UserForgotPassword):
    return change_password_by_code_api(data)



@router.post("/change-password/old")
def change_password_by_old_password(request, data: UserChangeOldPassword):
    return change_password_old_api(data)

