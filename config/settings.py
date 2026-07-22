from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    """全局配置类，支持从.env文件和环境变量读取"""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    env:str = "dev" # dev/test/prod


    # PostgreSQL配置
    pg_host: str = "127.0.0.1"
    pg_port: int = 5432
    pg_user: str = "alphatrend"
    pg_password: str = "alphatrend123"
    pg_database: str = "alphatrend"
    

    # ClickHouse配置
    ch_host: str = "127.0.0.1"
    ch_port: int = 8123
    ch_user: str = "default"
    ch_password: str = ""
    ch_database: str = "alphatrend"

    # Redis配置
    redis_host: str = "127.0.0.1"
    redis_port: int = 6379
    redis_db: int = 0
    redis_password: Optional[str] = None

    # 策略默认参数
    default_donchian_period: int = 20  # 唐奇安通道周期
    default_atr_period: int = 14       # ATR周期
    default_atr_multiplier: float = 2.0  # ATR止损倍数
    default_risk_per_trade: float = 0.01  # 单笔风险比例1%
    
    # 风控默认参数
    max_position_ratio: float = 0.5  # 最大总持仓敞口比例
    max_daily_drawdown: float = 0.03  # 单日最大回撤熔断阈值
    max_total_drawdown: float = 0.15  # 总最大回撤熔断阈值


settings = Settings()
