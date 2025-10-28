from ninja import NinjaAPI
from .models import Profilee
from .schemas import ProfileSchemaIn, ProfileSchemaOut
from django.shortcuts import get_object_or_404

api = NinjaAPI()

@api.api_operation(['POST', 'PATCH'], '/profile/{profile_id}')
def update_profile(request, profile_id: int, inst: ProfileSchemaIn):
    profile = get_object_or_404(Profilee, id=profile_id)
    for attr, value in inst.dict(exclude_unset=True).items():
        setattr(profile, attr, value)
    profile.save()
    return {'success': True}


@api.get('/profile/{profile_id}', response=ProfileSchemaOut)
def get_profile(request, profile_id: int):
    profile = get_object_or_404(Profilee, id=profile_id)
    return profile