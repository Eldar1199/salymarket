from ninja import Schema

class PostImageSchemaIn(Schema):
    image: str
    

class PostImageSchemaOut(Schema):
    id: int
    image: str


class PostImageSchemaMessage(Schema):
    message: str


class CategorySchema(Schema):
    id: int
    name: str