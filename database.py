

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-64e87454adc94fd9a835fff22531c0a0-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzE3NjQ1NjgsInAiOnsicm9hIjp7Im5zIjpbImQxNmI4YmVhLTFiM2QtNDIwMy05NjQ2LWU0OGJmYWZmYzcxOSJdfSwicnciOnsibnMiOlsiZDE2YjhiZWEtMWIzZC00MjAzLTk2NDYtZTQ4YmZhZmZjNzE5Il19fSwicmlkIjoiNGJlZWMwYjUtZjBmZi00OTZlLWJjNGQtMTQzOTYyYWEyMTMzIn0.IbTXVmAJubSj751oKERIbd-UWYjXO4Q-tDMzlqUjVbWsPxXiQal9MAbKdsmUrVAdYb6P5iOJhxd_fVuuE50AAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

