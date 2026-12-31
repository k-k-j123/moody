import os
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./moody.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)


class Base(DeclarativeBase):
    pass


sessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

    