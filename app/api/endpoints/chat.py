from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.chat_schema import ChatRequest, ChatResponse, ChatResponseData
from app.db.session import get_db
from app.services.intent_service import intent_service
from app.services.query_service import query_service
from app.services.llm_service import llm_service
from app.models.business_data import ChatHistory

router = APIRouter()

@router.post("/ask", response_model=ChatResponse)
async def ask_digital_human(request: ChatRequest, db: Session = Depends(get_db)):
    """
    接收前端数字人的提问，意图识别 -> 本地数据查询 -> 大模型总结 -> 返回响应
    """
    user_query = request.query
    
    # 1. 意图识别
    intent = intent_service.recognize_intent(user_query)
    
    # 2. 数据查询
    raw_data = {}
    if intent == "sales_query":
        raw_data = query_service.get_sales_data(db)
    elif intent == "greeting":
        raw_data = {"message": "通用问候，无特定数据"}
    elif intent == "scene_navigation":
        raw_data = {"action": "move_camera", "target": user_query}
    else:
        raw_data = {"message": "暂时不支持该类数据的查询。"}
        
    # 3. 大模型总结
    answer = await llm_service.generate_summary(user_query, raw_data, intent=intent)
    
    # 4. 记录历史对话 (异步或后台任务更佳，这里为了简单直接同步写入)
    chat_record = ChatHistory(
        session_id=request.session_id,
        user_id=request.user_id,
        user_query=user_query,
        intent=intent,
        llm_answer=answer
    )
    db.add(chat_record)
    db.commit()
    
    # 5. 组装响应
    return ChatResponse(
        code=200,
        message="success",
        data=ChatResponseData(
            answer=answer,
            intent=intent,
            raw_data=raw_data
        )
    )
