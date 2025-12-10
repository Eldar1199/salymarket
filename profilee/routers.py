from ninja import Router
from api.profile.schemas.schema_profile import ProfileSchema, ProfileSchemaOut
from api.profile.api_profile import update_profile_api, get_profile_api

router = Router()

@router.api_operation(['PUT', 'PATCH'], '/profile/{profile_id}')
def update_profile(request, profile_id: int, inst: ProfileSchema):
    return update_profile_api(profile_id=profile_id, inst=inst)


@router.get('/profile/{profile_id}', response=ProfileSchemaOut)
def get_profile(request, profile_id: int):
    return get_profile_api(profile_id=profile_id)