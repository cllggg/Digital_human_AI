import httpx
from app.core.config import settings

class LLMService:
    async def generate_summary(self, query: str, data: dict, intent: str = "unknown_intent") -> str:
        """
        调用星海大模型，基于数据进行总结提炼。
        当前使用 mock 实现，因为需要真实的 API key 和 Endpoint。
        """
        if settings.XINGHAI_API_KEY == "your_api_key_here" or not settings.XINGHAI_API_KEY:
            # 针对不同意图的 Mock 兜底返回
            if intent == "greeting":
                return "您好！我是您的专属数字人助手。您可以问我关于生产监控、各产线生产数据、设备状态、设备告警等问题，我随时为您服务。"
            
            if intent == "scene_navigation":
                return f"好的，马上为您执行：{query}。正在切换视角..."
                
            if "message" in data and "未找到" in data["message"]:
                return f"抱歉，我没有查到相关的业务数据，您想看哪天的数据呢？"
            
            if intent == "sales_query" and data:
                summary = f"根据您的提问：'{query}'。我为您查询了最新的数据："
                for region, metrics in data.items():
                    summary += f"{region}实际销售额为{metrics['sales_amount']}，目标{metrics['target_amount']}，达成率{metrics['completion_rate']}%；"
                summary += "总体表现非常不错，继续保持哦！"
                return summary
                
            return "我收到您的指令了，但目前无法为您提供更详细的总结。"
            
        # 真实的星海大模型 API 调用逻辑 (示意)
        prompt = f"""
        你是一个大屏数字孪生系统中的数字人助手。请根据用户的提问和后台提供的数据，生成一段自然流畅、适合语音播报的回答。
        
        用户提问: {query}
        后台数据: {data}
        
        回答要求:
        1. 语气亲切、自然。
        2. 准确传达数据中的核心指标（如销售额、达成率等）。
        3. 不要说出“根据提供的数据”等机器感强的话。
        """
        
        async with httpx.AsyncClient() as client:
            headers = {"Authorization": f"Bearer {settings.XINGHAI_API_KEY}"}
            payload = {
                "model": "xinghai-model-name",
                "messages": [{"role": "user", "content": prompt}]
            }
            try:
                response = await client.post(
                    f"{settings.XINGHAI_API_BASE}/v1/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=10.0
                )
                response.raise_for_status()
                result = response.json()
                return result["choices"][0]["message"]["content"]
            except Exception as e:
                print(f"LLM API Error: {e}")
                return "抱歉，我现在的大脑有些开小差，请稍后再试一次。"

llm_service = LLMService()
