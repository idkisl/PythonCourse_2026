# Field: ограничения отдельных полей.
from pydantic import BaseModel, Field, ValidationError

class Book(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    pages: int = Field(gt=0)


try:
    print(Book(title='Метель', pages=100))
    print(Book(title='Метель', pages=-5))
except ValidationError as error:
    print(error)
