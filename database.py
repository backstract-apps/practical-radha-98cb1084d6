

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5b3b3bf7c58c4a1796f0ae7600c32a5f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI2ODk2MDIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNiYzg4LTk4MDEtNzY4Yy05NTU5LTVlMzI2ZWFjMmUyMiJdfSwicnciOnsibnMiOlsiMDE5Y2JjODgtOTgwMS03NjhjLTk1NTktNWUzMjZlYWMyZTIyIl19fSwicmlkIjoiMWI4NTk4MmEtZDA5ZC00Y2NmLTlkMmYtMDcxMzg5MDNlZDQ1In0.gPkJOXHv73vRL62jOLQ7K-b44qPlqt5QwqAuN5HURRMLs9dPglLjxXO-lyJb5iVb8lMF2JZAeMX_jYcrUsyJBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

