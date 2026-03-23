from sqlalchemy.orm import Session
from app.models.business_data import BusinessMetrics
from datetime import date, timedelta

class QueryService:
    @staticmethod
    def get_sales_data(db: Session, target_date: date = None):
        """
        根据意图和日期查询销售数据。
        为了演示，默认查询最新一天的数据。
        """
        if target_date is None:
            # 默认前一天的数据
            target_date = date.today() - timedelta(days=1)
            
        metrics = db.query(BusinessMetrics).filter(BusinessMetrics.metric_date == target_date).all()
        
        if not metrics:
            return {"message": f"未找到 {target_date} 的数据。"}
            
        result = {}
        for m in metrics:
            result[m.region] = {
                "sales_amount": m.sales_amount,
                "target_amount": m.target_amount,
                "completion_rate": round(m.sales_amount / m.target_amount * 100, 2) if m.target_amount else 0
            }
            
        return result

query_service = QueryService()
