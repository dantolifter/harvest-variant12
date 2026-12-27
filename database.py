import os
import sys
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()


class Record(Base):
    __tablename__ = 'records'

    id = Column(Integer, primary_key=True)
    culture = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    area = Column(Float, nullable=False)
    yield_ = Column(Float, nullable=False)
    production_cost = Column(Float, nullable=False)
    cost = Column(Float, nullable=False)
    labor = Column(Float, nullable=False)
    price = Column(Float, nullable=False)
    marketability = Column(Float, nullable=False)
    gross_harvest = Column(Float, nullable=False)
    sales_quantity = Column(Float, nullable=False)
    net_income = Column(Float, nullable=False)
    gross_income = Column(Float, nullable=False)
    profitability = Column(Float, nullable=False)


def db_path():
    if getattr(sys, 'frozen', False):
        base = os.path.dirname(sys.executable)
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, 'harvest.db')


engine = create_engine(f'sqlite:///{db_path()}')
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()

CULTURES = ['Ячмень', 'Озимая пшеница', 'Горох']
MARKETABILITY = [0.8, 0.9, 0.95]
PRICES = [1.2, 0.9, 2.1]
