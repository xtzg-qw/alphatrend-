import pandas as pd
from data.db.ch_client import ClickHouseClient
from typing import Optional

class BarLoader:
    """K线数据加载器，统一封装行情数据读取逻辑"""

    def __init__(self):
        self.ch_client = ClickHouseClient()

    def load_daily_bars(
        self,
        symbol: str,
        start_date: str,
        end_date: str
    ) -> pd.DataFrame:
        """
        加载指定品种的日线行情数据
        返回标准化DataFrame：trade_date, open, high, low, close, volume, open_interest
        按日期升序排列
        """
        sql = f"""
        SELECT trade_date, open, high, low, close, volume, open_interest
        FROM dwd_daily_bar
        WHERE symbol = '{symbol}'
          AND trade_date BETWEEN '{start_date}' AND '{end_date}'
        ORDER BY trade_date ASC
        """
        data = self.ch_client.query(sql)
        df = pd.DataFrame(data)
        if df.empty:
            return df
        df["trade_date"] = pd.to_datetime(df["trade_date"])
        return df.sort_values("trade_date").reset_index(drop=True)

    def load_bars_from_csv(self, file_path: str) -> pd.DataFrame:
        """从CSV文件加载数据，用于本地测试，不用连数据库"""
        df = pd.read_csv(file_path)
        df["trade_date"] = pd.to_datetime(df["trade_date"])
        return df.sort_values("trade_date").reset_index(drop=True)
