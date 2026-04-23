from typing import Optional, List
from fastapi import APIRouter, Depends, Query, Path
from sqlalchemy.ext.asyncio import AsyncSession
from orm.database import get_async_session
from orm.models import Book
from services.book_op import BookOp

book_router = APIRouter(prefix="/book_manager", tags=["书籍管理"])


# POST /book_manager/books
# Body: [{"title","author","publish_date"},...]
@book_router.post("/books")
async def add_books(
    books: List[Book],
    session: AsyncSession = Depends(get_async_session)
) -> List[Book]:
    all_books: List[Book] = []
    for book in books:
        created = await BookOp.CreateBook(book, session)
        all_books.append(created)
    return all_books


# GET /book_manager/books
# 无参数：查全部
# ?title={keyword}：按书名关键字查找
# ?author={name}：按作者查找
# ?title={t}&author={a}：按书名和作者同时查找
@book_router.get("/books")
async def get_books(
    title: Optional[str] = Query(None, min_length=1, max_length=50, description="书名关键字"),
    author: Optional[str] = Query(None, min_length=1, max_length=30, description="作者姓名"),
    session: AsyncSession = Depends(get_async_session)
) -> List[Book]:
    if title and author:
        return await BookOp.GetBooksByTitleAndAuthor(title, author, session)
    elif title:
        return await BookOp.GetBooksByTitle(title, session)
    elif author:
        return await BookOp.GetBooksByAuthor(author, session)
    else:
        return await BookOp.GetAllBooks(session)


# GET /book_manager/books/search?keyword={k}
@book_router.get("/books/search")
async def search_books(
    keyword: str = Query(..., min_length=1, max_length=50, description="搜索关键字"),
    session: AsyncSession = Depends(get_async_session)
) -> List[Book]:
    return await BookOp.GetBooksByTitleOrAuthor(keyword, session)


# PUT /book_manager/books/{id}
# Path: id + Body: {"title","author","publish_date"}
@book_router.put("/books/{book_id}")
async def update_book(
    new_book: Book,
    book_id: int = Path(..., ge=0, description="书籍ID"),
    session: AsyncSession = Depends(get_async_session)
) -> Optional[Book]:
    return await BookOp.UpdateBook(book_id, new_book, session)


# DELETE /book_manager/books/{id}
# Path: id
@book_router.delete("/books/{book_id}")
async def delete_book(
    book_id: int = Path(..., ge=0, description="书籍ID"),
    session: AsyncSession = Depends(get_async_session)
) -> Optional[Book]:
    return await BookOp.DelBook(book_id, session)
