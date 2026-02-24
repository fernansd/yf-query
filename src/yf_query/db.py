import os
import sqlite3
from pathlib import Path
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, UniqueConstraint
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class StockData(Base):
    __tablename__ = 'stock_data'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ticker = Column(String(10), nullable=False)
    timestamp = Column(DateTime, nullable=False)
    open_price = Column(Float)
    high_price = Column(Float)
    low_price = Column(Float)
    close_price = Column(Float)
    volume = Column(Float)
    
    __table_args__ = (UniqueConstraint('ticker', 'timestamp', name='_ticker_timestamp_uc'),)

def get_db_path() -> Path:
    home = Path.home()
    app_dir = home / '.yf-query'
    app_dir.mkdir(parents=True, exist_ok=True)
    return app_dir / 'finance.db'

def get_engine():
    db_path = get_db_path()
    engine = create_engine(f'sqlite:///{db_path}')
    return engine

def init_db():
    engine = get_engine()
    Base.metadata.create_all(engine)

def get_session():
    engine = get_engine()
    Session = sessionmaker(bind=engine)
    return Session()
