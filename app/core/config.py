import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Digital Human Agent API"
    API_V1_STR: str = "/api/v1"
    
    # 数据库配置 (优先从环境变量读取)
    # 本地开发默认使用 sqlite
    DATABASE_URL: str = "sqlite:///./digital_human.db"
    
    # 星海大模型配置
    XINGHAI_API_KEY: str = ""
    XINGHAI_API_BASE: str = "https://api.xinghai.example.com" # 请替换为真实的API地址
    
    # 业务数据同步配置
    BUSINESS_SYSTEM_URL: str = ""
    BUSINESS_SYSTEM_TOKEN: str = ""
    
    class Config:
        env_file = ".env"

settings = Settings()
