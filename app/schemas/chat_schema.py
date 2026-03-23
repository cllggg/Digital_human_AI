from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

class ChatRequest(BaseModel):
    session_id: str = Field(..., description="会话ID，用于维持多轮对话上下文")
    user_id: Optional[str] = Field(None, description="用户唯一标识")
    query: str = Field(..., description="用户的自然语言提问")

class ChatResponseData(BaseModel):
    answer: str = Field(..., description="星海大模型生成的数字人播报话术")
    intent: str = Field(..., description="识别出的意图类别")
    raw_data: Optional[Dict[str, Any]] = Field(None, description="查询到的本地原始数据")

class ChatResponse(BaseModel):
    code: int = 200
    message: str = "success"
    data: ChatResponseData
