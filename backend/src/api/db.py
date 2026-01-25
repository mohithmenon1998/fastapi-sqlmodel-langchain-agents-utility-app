import os
from sqlmodel import create_engine, Session, SQLModel
from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise NotImplementedError("`DATABASE_URL` needs to be set ")

engine = create_engine(url=DATABASE_URL) 

#session
def get_session():
    with Session(engine) as session:
        yield session

def init_db():
    print("creating database ...")
    SQLModel.metadata.create_all(engine)
    
    