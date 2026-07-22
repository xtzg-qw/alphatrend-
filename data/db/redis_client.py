import redis
from config.settings import settings

class RedisClient:
    """Redis单例客户端，负责实时缓存数据"""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_conn()
        return cls._instance

    def _init_conn(self):
        self.r = redis.Redis(
            host=settings.redis_host,
            port=settings.redis_port,
            db=settings.redis_db,
            password=settings.redis_password,
            decode_responses=True
        )

    def get(self, key: str):
        return self.r.get(key)

    def set(self, key: str, value, ex=None):
        self.r.set(key, value, ex=ex)

    def exists(self, key: str) -> bool:
        return self.r.exists(key) > 0

    def close(self):
        self.r.close()