from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime

scheduler = AsyncIOScheduler()

def sync_business_data_job():
    """
    定时同步业务数据的任务逻辑。
    在这里应当编写调用外部业务系统接口并写入本地数据库的代码。
    """
    print(f"[{datetime.now()}] 正在执行业务数据定时同步任务...")
    # TODO: 1. 请求 settings.BUSINESS_SYSTEM_URL 拉取数据
    # TODO: 2. 清洗/转换数据格式
    # TODO: 3. 保存到本地数据库 (BusinessMetrics 表)
    print(f"[{datetime.now()}] 同步任务执行完毕。")

def start_scheduler():
    # 每天凌晨 2 点执行同步任务
    scheduler.add_job(sync_business_data_job, 'cron', hour=2, minute=0)
    scheduler.start()
    print("定时同步任务调度器已启动。")
