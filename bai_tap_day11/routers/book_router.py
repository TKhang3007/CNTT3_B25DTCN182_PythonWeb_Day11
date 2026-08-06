from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.book_schema import BookCreate, BookResponse
from services import book_service

router = APIRouter(prefix="/api/v1/books", tags=["Books"])

@router.post("", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate,db: Session = Depends(get_db)):
    return book_service.create_book(book, db)

@router.get("", response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db)):
    return book_service.get_books(db)

@router.get("/search")
def search_books(query: str, db: Session = Depends(get_db)):
    return book_service.search_books(query, db)

@router.get("/borrow-warning")
def borrow_warning(threshold: int = 5, db: Session = Depends(get_db)):
    return book_service.borrow_warning(threshold, db)

@router.get("/top-borrowed")
def top_borrowed(limit: int = 5,db: Session = Depends(get_db)):
    return book_service.top_borrowed(limit, db)

@router.get("/{id}", response_model= BookResponse)
def get_book(id: int, db: Session = Depends(get_db)):
    book = book_service.get_book(id, db)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.put("/{id}", response_model= BookResponse)
def update_book(id: int, book: BookCreate, db: Session = Depends(get_db)):
    updated = book_service.update_book(id, book, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Book not found")
    return updated

@router.delete("/{id}")
def delete_book(id: int, db: Session = Depends(get_db)):
    delete = book_service.delete_book(id, db)
    if not delete:
        raise HTTPException(status_code=404, detail="Book not found")
    return {
        "message": "Delete successfully"
    }