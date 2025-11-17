from ninja import NinjaAPI
from post.api import router as post_router

api = NinjaAPI()



api.add_router('/post/', post_router)
api.add_router('/profile/', 'profilee.api.router')
api.add_router('/images/', 'category.api.router')