from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

URLDATABASE = 'mysql+pymysql://root:khang30072007@localhost:3306/library_db'

engine = create_engine(URLDATABASE)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()