from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# PostgreSQL Database URL (database name lowercase)
DATABASE_URL = "postgresql://postgres:raj96nita85@localhost:5432/neo_ai"

# Create Engine
engine = create_engine(DATABASE_URL)

# Create Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency for DB access
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
