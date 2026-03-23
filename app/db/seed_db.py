from app.db.session import SessionLocal
from app.models.business_data import BusinessMetrics
from datetime import date, timedelta

def seed_mock_data():
    db = SessionLocal()
    try:
        # Check if we already have data
        existing = db.query(BusinessMetrics).first()
        if existing:
            print("Mock data already exists.")
            return

        target_date = date.today() - timedelta(days=1)
        
        mock_data = [
            BusinessMetrics(metric_date=target_date, region="华东战区", sales_amount=5000000.0, target_amount=4500000.0),
            BusinessMetrics(metric_date=target_date, region="华南战区", sales_amount=4000000.0, target_amount=4000000.0),
            BusinessMetrics(metric_date=target_date, region="华北战区", sales_amount=3200000.0, target_amount=3500000.0),
        ]
        
        db.add_all(mock_data)
        db.commit()
        print("Mock data seeded successfully.")
    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_mock_data()
