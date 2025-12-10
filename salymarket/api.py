from ninja import NinjaAPI
from post.routers import router as post_router
from category.routers import router as category_router
from profilee.routers import router as profile_router
from users.routers import router as user_router

api = NinjaAPI(urls_namespace='users')



api.add_router('/post/', post_router)
api.add_router('/profile/', profile_router)
api.add_router('/category/', category_router)
api.add_router('/users/', user_router)