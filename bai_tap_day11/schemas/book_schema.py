from pydantic import BaseModel, ConfigDict

class BookCreate(BaseModel):
    title: str
    author: str
    category: str
    price: float
    borrow_count: int = 0
    available_quantity: int = 0

class BookResponse(BookCreate):
    id: int

    model_config = ConfigDict(from_attributes = True)