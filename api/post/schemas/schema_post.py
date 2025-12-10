import uuid
from ninja import Schema
from datetime import datetime
from typing import List, Optional, Annotated
from ninja import FilterSchema, FilterLookup
from decimal import Decimal
from api.users.schemas.schema_user import UserCreateSchemaOut
from api.category.schemas.schema_category import PostImageSchemaIn,CategorySchema


class PostSchema(Schema):
    title: str = None
    description: str = None
    category_id: int
    owner_id: int
    currency: str = None
    condition: str = None
    created_at: datetime = None
    updated_at: datetime = None
    is_active: bool = True
    price: Optional[Decimal] = None
    views: int = None


class PostSchemaIn(PostSchema):
    pass


class PostPutPatchSchema(Schema):
    title: str = None
    description: str = None
    category_id: int = None
    owner_id: int = None
    currency: str = None
    condition: str = None
    created_at: datetime = None
    updated_at: datetime = None
    is_active: bool = True
    price: Optional[int] = None
    views: int = None


class PostSchemaOut(PostSchema):
    id: uuid.UUID
    images: List[PostImageSchemaIn] = []


class PostFilterSchema(FilterSchema):
    title: Optional[str] = None
    description: Optional[str] = None
    updated_at: Optional[datetime] = None
    views: Optional[int] = None
    category_id: Optional[int] = None
    owner_id: Optional[int] = None
    price: Annotated[Optional[Decimal], FilterLookup('price__lte')] = None


class PostAndCategorySchema(PostSchema):
    id: uuid.UUID
    category: CategorySchema
    owner: UserCreateSchemaOut


    @staticmethod
    def resolve_path(obj, context):
        request = context['request']
        print(request)
        return request.path