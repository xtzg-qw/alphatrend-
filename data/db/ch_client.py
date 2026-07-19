from clickhouse_driver import Client
from config.settings import settings
from typing import List, Dict

class ClickHouseClient:
    """ClickHouse单例客户端，负责行情时序数据读写"""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_conn()
        return cls._instance

    def _init_conn(self):
        self.client = Client(
            host=settings.ch_host,
            port=settings.ch_port,
            user=settings.ch_user,
            password=settings.ch_password,
            database=settings.ch_database
        )

    def query(self, sql: str) -> List[Dict]:
        """执行查询，返回字典列表"""
        return self.client.query_dataframe(sql).to_dict("records")

    def insert_df(self, table_name: str, df):
        """批量插入DataFrame数据"""
        self.client.insert_dataframe(
            f"INSERT INTO {table_name} VALUES",
            df,
            settings={"use_numpy": True}
        )

    def close(self):
        self.client.disconnect()
