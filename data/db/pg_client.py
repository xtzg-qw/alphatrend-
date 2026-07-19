import psycopg2
from psycopg2.extras import RealDictCursor
from config.settings import settings
from typing import List, Dict, Optional

class PostgresClient:
    """PostgreSQL单例客户端，负责业务数据读写"""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_conn()
        return cls._instance

    def _init_conn(self):
        """初始化数据库连接"""
        self.conn = psycopg2.connect(
            host=settings.pg_host,
            port=settings.pg_port,
            user=settings.pg_user,
            password=settings.pg_password,
            dbname=settings.pg_database
        )
        self.conn.autocommit = True

    def execute_query(self, sql: str, params: tuple = ()) -> List[Dict]:
        """执行查询语句，返回字典列表"""
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, params)
            return [dict(row) for row in cur.fetchall()]

    def execute_update(self, sql: str, params: tuple = ()) -> int:
        """执行写入/更新语句，返回影响行数"""
        with self.conn.cursor() as cur:
            cur.execute(sql, params)
            return cur.rowcount

    def close(self):
        if self.conn:
            self.conn.close()
