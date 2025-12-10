from ninja import NinjaAPI
from api.post.api_post import router as post_router
from api.category.api_category import router as category_router
from api.profile.api_profile import router as profile_router
from api.users.api_user import router as user_router

api = NinjaAPI(urls_namespace='users')



api.add_router('/post/', post_router)
api.add_router('/profile/', profile_router)
api.add_router('/category/', category_router)
api.add_router('/users/', user_router)