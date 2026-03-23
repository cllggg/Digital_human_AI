from sqlalchemy import Column, Integer, String, Float, DateTime, Date
from datetime import datetime
from app.db.session import Base

class ChatHistory(Base):
    __tablename__ = "chat_history"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String(50), index=True)
    user_id = Column(String(50), nullable=True)
    user_query = Column(String(500))
    intent = Column(String(50))
    llm_answer = Column(String(1000))
    created_at = Column(DateTime, default=datetime.utcnow)

class BusinessMetrics(Base):
    __tablename__ = "business_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    metric_date = Column(Date, index=True)
    region = Column(String(50), index=True)
    sales_amount = Column(Float)
    target_amount = Column(Float)
    sync_time = Column(DateTime, default=datetime.utcnow)
