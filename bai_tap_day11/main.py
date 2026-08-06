from fastapi import FastAPI
from database import Base, engine
from routers.book_router import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API", version="1.0")

app.include_router(router)