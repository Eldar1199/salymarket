from ninja import Schema

class PostImageSchema(Schema):
    id: int
    image: str