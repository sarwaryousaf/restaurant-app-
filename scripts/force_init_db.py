
import sys
import os

# Add root to path
sys.path.append(os.getcwd())

from app.db import init_db, engine, Base
from app.models.sql import Order

def force_init():
    print("Dropping all tables...")
    Base.metadata.drop_all(bind=engine)
    print("Creating all tables...")
    Base.metadata.create_all(bind=engine)
    print("Database initialized.")

if __name__ == "__main__":
    force_init()
