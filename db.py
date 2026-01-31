from sqlmodel import create_engine
from sqlmodel import SQLModel, create_engine, Session

DATABASE_URL = "mysql+pymysql://vaqif1xv_python:Zz80i5esl&YD@vaqif1xv.beget.tech:3306/vaqif1xv_python"

engine = create_engine(
    DATABASE_URL,
    echo=True
)
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
def get_session():
    with Session(engine) as session:
        yield session