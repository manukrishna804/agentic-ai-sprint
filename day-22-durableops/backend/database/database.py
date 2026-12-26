from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.database.models import Base


DATABASE_URL = "sqlite:///./durableops.db"


engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def init_db():

    Base.metadata.create_all(bind=engine)

    print("Database initialized successfully!")


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()