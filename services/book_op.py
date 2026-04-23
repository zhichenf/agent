from datetime import date
from orm.models import Book
from fastapi import HTTPException
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError, OperationalError, SQLAlchemyError


class BookOp:
    # 增
    @staticmethod
    async def CreateBook(book: Book, session: AsyncSession) -> Book:
        try:
            if isinstance(book.publish_date, str):
                book.publish_date = date.fromisoformat(book.publish_date)
            session.add(book)
            await session.commit()
            await session.refresh(book)
            return book
        except IntegrityError:
            await session.rollback()
            raise HTTPException(status_code=409, detail="数据冲突，可能已存在相同记录")
        except OperationalError:
            await session.rollback()
            raise HTTPException(status_code=503, detail="数据库连接异常")
        except SQLAlchemyError as e:
            await session.rollback()
            raise HTTPException(status_code=500, detail=f"数据库操作失败: {str(e)}")

    # 删
    @staticmethod
    async def DelBook(book_id: int, session: AsyncSession) -> Optional[Book]:
        try:
            book = await session.get(Book, book_id)
            if not book:
                return None
            await session.delete(book)
            await session.commit()
            return book
        except IntegrityError:
            await session.rollback()
            raise HTTPException(status_code=409, detail="删除失败，存在关联数据约束")
        except OperationalError:
            await session.rollback()
            raise HTTPException(status_code=503, detail="数据库连接异常")
        except SQLAlchemyError as e:
            await session.rollback()
            raise HTTPException(status_code=500, detail=f"数据库操作失败: {str(e)}")

    # 改
    @staticmethod
    async def UpdateBook(book_id: int, new_book: Book, session: AsyncSession) -> Optional[Book]:
        try:
            book = await session.get(Book, book_id)
            if not book:
                return None

            book.title = new_book.title
            book.author = new_book.author
            if isinstance(new_book.publish_date, str):
                book.publish_date = date.fromisoformat(new_book.publish_date)
            else:
                book.publish_date = new_book.publish_date

            await session.commit()
            await session.refresh(book)
            return book
        except IntegrityError:
            await session.rollback()
            raise HTTPException(status_code=409, detail="更新失败，数据冲突")
        except OperationalError:
            await session.rollback()
            raise HTTPException(status_code=503, detail="数据库连接异常")
        except SQLAlchemyError as e:
            await session.rollback()
            raise HTTPException(status_code=500, detail=f"数据库操作失败: {str(e)}")

    # 查：获取全部书籍
    @staticmethod
    async def GetAllBooks(session: AsyncSession) -> List[Book]:
        try:
            statement = select(Book)
            result = await session.execute(statement)
            return result.scalars().all()
        except OperationalError:
            raise HTTPException(status_code=503, detail="数据库连接异常")
        except SQLAlchemyError as e:
            raise HTTPException(status_code=500, detail=f"数据库操作失败: {str(e)}")

    # 查：按书名关键字查找
    @staticmethod
    async def GetBooksByTitle(keyword: str, session: AsyncSession) -> List[Book]:
        try:
            statement = select(Book).where(Book.title.contains(keyword))
            result = await session.execute(statement)
            return result.scalars().all()
        except OperationalError:
            raise HTTPException(status_code=503, detail="数据库连接异常")
        except SQLAlchemyError as e:
            raise HTTPException(status_code=500, detail=f"数据库操作失败: {str(e)}")

    # 查：按作者查找
    @staticmethod
    async def GetBooksByAuthor(author: str, session: AsyncSession) -> List[Book]:
        try:
            statement = select(Book).where(Book.author == author)
            result = await session.execute(statement)
            return result.scalars().all()
        except OperationalError:
            raise HTTPException(status_code=503, detail="数据库连接异常")
        except SQLAlchemyError as e:
            raise HTTPException(status_code=500, detail=f"数据库操作失败: {str(e)}")

    # 查：按书名或作者查找（任一匹配）
    @staticmethod
    async def GetBooksByTitleOrAuthor(keyword: str, session: AsyncSession) -> List[Book]:
        try:
            statement = select(Book).where(
                or_(
                    Book.title.contains(keyword),
                    Book.author.contains(keyword)
                )
            )
            result = await session.execute(statement)
            return result.scalars().all()
        except OperationalError:
            raise HTTPException(status_code=503, detail="数据库连接异常")
        except SQLAlchemyError as e:
            raise HTTPException(status_code=500, detail=f"数据库操作失败: {str(e)}")

    # 查：按书名和作者同时查找（都匹配）
    @staticmethod
    async def GetBooksByTitleAndAuthor(title: str, author: str, session: AsyncSession) -> List[Book]:
        try:
            statement = select(Book).where(
                Book.title.contains(title),
                Book.author.contains(author)
            )
            result = await session.execute(statement)
            return result.scalars().all()
        except OperationalError:
            raise HTTPException(status_code=503, detail="数据库连接异常")
        except SQLAlchemyError as e:
            raise HTTPException(status_code=500, detail=f"数据库操作失败: {str(e)}")