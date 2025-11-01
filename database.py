from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url = "postgresql://postgres:Ayush%402005@localhost:5432/telusko"
engine = create_engine(db_url)
SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
