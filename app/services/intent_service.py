class IntentService:
    @staticmethod
    def recognize_intent(query: str) -> str:
        """
        基于自然语言提问，识别用户意图。
        支持模糊匹配关键业务词汇。
        后续可替换为调用星海大模型的意图识别API或本地小模型。
        """
        query = query.lower()
        
        # 销售/整体情况意图：支持模糊描述如"情况"、"业绩"、"表现"
        sales_keywords = ["销售", "达标", "情况", "业绩", "表现", "战区"]
        if any(keyword in query for keyword in sales_keywords):
            return "sales_query"
            
        # 场景导航意图
        nav_keywords = ["去", "看看", "切换", "导航到"]
        if any(keyword in query for keyword in nav_keywords):
            return "scene_navigation"
            
        # 库存查询意图
        if "库存" in query:
            return "inventory_query"
            
        # 问候意图
        greeting_keywords = ["你好", "谁", "名字"]
        if any(keyword in query for keyword in greeting_keywords):
            return "greeting"
            
        return "unknown_intent"

intent_service = IntentService()
