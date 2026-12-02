from src.auth.database import Base, engine
from src.auth import models


def initialize_database():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    initialize_database()
    print("AtlasIQ authentication database initialized successfully.")
