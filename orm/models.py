from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import date

class Book(SQLModel, table = True):
    id : Optional[int] = Field(
        default = None,
        primary_key = True,
        description = 'book id'
    )

    title : str = Field(
        index = True,
        nullable = False,
        description = 'book title'
    )

    author : str = Field(
        default = '佚名',
        description = 'book author name'
    )

    publish_date : Optional[date] = Field(
        description = 'book publish date'
    )