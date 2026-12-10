from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
# DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/std_management"

DATABASE_URL = "postgresql+psycopg2://student_management_m6l8_user:HgHaytH0Hd7NfiOCwJUsddqX1JTBLrmM@dpg-dcce1vdbedkc73dsgatg-a.oregon-postgres.render.com/student_management_m6l8"
engine = create_engine(DATABASE_URL)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# database file
