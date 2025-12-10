from django.shortcuts import get_object_or_404
from profilee.models import Profilee
from profilee.models import Profilee

def update_profile_api(profile_id, inst):
    profile = get_object_or_404(Profilee, id=profile_id)
    for attr, value in inst.dict(exclude_unset=True).items():
        setattr(profile, attr, value)
    profile.save()
    return {'success': True}


def get_profile_api(profile_id):
    profile = get_object_or_404(Profilee, id=profile_id)
    return profile