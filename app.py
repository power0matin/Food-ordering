from model.entity import Base
from model.database import engine
from view.customer_view import CustomerView


def initialize_database() -> None:
    """Create missing tables without dropping an existing database or its data."""
    Base.metadata.create_all(bind=engine)


def main() -> None:
    initialize_database()
    CustomerView()


if __name__ == "__main__":
    main()
