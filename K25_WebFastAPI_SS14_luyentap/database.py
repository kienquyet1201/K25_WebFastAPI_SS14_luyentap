from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

data_url = "mysql+pymysql:root:922007@localhost:3306/worldcup_db"

engine = create_engine(data_url)

SessionLocal = sessionmaker(autoflush=False,autocommit = False, bind = engine)

Base = declarative_base()

def get_db ():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()