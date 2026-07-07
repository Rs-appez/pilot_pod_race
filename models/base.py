from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


class Base(DeclarativeBase):
    pass


engine = create_engine("sqlite:///database.db", echo=True)
session_maker = sessionmaker(bind=engine)


def get_session():
    try:
        session = session_maker()
        yield session
        session.commit()
    except:
        session.rollback()
        raise
    finally:
        session.close()
