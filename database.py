

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5be855e4cdac43b6a4535fe38554f799-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODAyOTY2OTEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU4MWYzLWE1MDEtNzc0NC05ZmY5LWVkNTRjYmM4MTNiZSJdfSwicnciOnsibnMiOlsiMDE5ZTgxZjMtYTUwMS03NzQ0LTlmZjktZWQ1NGNiYzgxM2JlIl19fSwicmlkIjoiZTFiYmJjMDgtOTg5Ni00MWE1LThiOGEtNDM1ZjUzM2YyYzVkIn0.dgRk8lnkK2pWO7pdABtorKdhc6i8SXqPOLAQC_YkkfqwfCe3c_ADkCN1PvwQf4o8MnxmmzOAMIM_yfN0p_oODA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

