from app.db.session import engine, Base
from app.models.business_data import ChatHistory, BusinessMetrics

def init_db():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully.")

if __name__ == "__main__":
    init_db()
