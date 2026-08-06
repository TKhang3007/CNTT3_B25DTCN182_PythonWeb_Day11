from sqlalchemy.orm import Session
from sqlalchemy import or_
from models.book_model import BookModel
from schemas.book_schema import BookCreate

def create_book(book: BookCreate, db: Session):
    new_book = BookModel(**book.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def get_books(db: Session):
    return db.query(BookModel).all()

def get_book(id: int, db: Session):
    return db.query(BookModel).filter(BookModel.id == id).first()

def update_book(id: int, book: BookCreate, db: Session):
    book_db = get_book(id, db)
    if not book_db:
        return None
    data = book.model_dump()
    for key, value in data.items():
        setattr(book_db, key, value)
    db.commit()
    db.refresh(book_db)
    return book_db

def delete_book(id: int, db: Session):
    book = get_book(id, db)
    if not book:
        return None
    db.delete(book)
    db.commit()
    return True

def search_books(query: str, db: Session):
    books = db.query(BookModel).filter(or_(BookModel.title.ilike(f"%{query}%"),BookModel.author.ilike(f"%{query}%"),BookModel.category.ilike(f"%{query}%"))).all()
    return books

def borrow_warning(threshold: int, db: Session):
    books = db.query(BookModel).filter(BookModel.available_quantity <= threshold).all()
    return books

def top_borrowed(limit: int, db: Session):
    books = db.query(BookModel).order_by(BookModel.borrow_count.desc()).limit(limit).all()
    return books