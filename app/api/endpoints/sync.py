from fastapi import APIRouter
from pydantic import BaseModel
from app.tasks.sync_scheduler import sync_business_data_job

router = APIRouter()

class SyncResponse(BaseModel):
    code: int = 200
    message: str
    data: dict

@router.post("/trigger", response_model=SyncResponse)
async def trigger_sync():
    """
    手动触发业务数据同步任务
    """
    # 立即触发一次同步逻辑
    sync_business_data_job()
    
    return SyncResponse(
        code=200,
        message="同步任务已在后台启动/执行完毕",
        data={"task_id": "sync-manual"}
    )
