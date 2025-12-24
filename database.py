

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-42b21a4e416f44c9b72f8c7029874e5a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2MTQ5NDIsInAiOnsicm9hIjp7Im5zIjpbIjA5NzFhZmEzLTRhZTgtNDIzYS1hNTBkLWUwZTYyNTAxYTc5MCJdfSwicnciOnsibnMiOlsiMDk3MWFmYTMtNGFlOC00MjNhLWE1MGQtZTBlNjI1MDFhNzkwIl19fSwicmlkIjoiZGQ1ZDBkZDctZDI5Yi00MDMwLThiYmUtZGM2OTM2N2U5Y2FkIn0.6sly7V2tMPjnm0c7lQU1Q3V8l8x1OmeY9Grbe3xEsRCTTFA-oTaLHMETMUW4wDr-QFfhfnp0Xkr9pSuaz_WzAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

