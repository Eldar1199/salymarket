import uuid
from ninja import Schema
from datetime import datetime
from typing import List, Optional
from category.schema import PostImageSchema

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
    price: Optional[int] = None
    views: int = None


class PostSchemaIn(PostSchema):
    pass


class PostPutPatchSchema(Schema):
    title: str = None
    description: str = None
    category_id: int
    owner_id: int
    currency: str = None
    condition: str = None
    created_at: datetime = None
    updated_at: datetime = None
    is_active: bool = True
    price: Optional[int] = None
    views: int = None


class PostSchemaOut(PostSchema):
    id: uuid.UUID
    images: List[PostImageSchema] = []

