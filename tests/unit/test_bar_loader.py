import os
import pandas as pd
import tempfile
from data.loader.bar_loader import BarLoader
import pytest

@pytest.fixture
def test_csv_file():
    """生成临时测试CSV文件"""
    data = """trade_date,open,high,low,close,volume,open_interest
2024-01-02,100,105,98,102,1000,500
2024-01-03,102,108,101,106,1200,520
2024-01-04,106,107,103,104,800,510
2024-01-05,104,110,102,109,1500,550
"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        f.write(data)
        file_path = f.name
    yield file_path
    os.unlink(file_path)

def test_load_csv_bars(test_csv_file):
    """测试CSV数据加载正确性"""
    loader = BarLoader()
    df = loader.load_bars_from_csv(test_csv_file)
    
    # 验证行数和列数
    assert len(df) == 4
    assert list(df.columns) == ["trade_date", "open", "high", "low", "close", "volume", "open_interest"]
    
    # 验证日期升序
    assert df["trade_date"].is_monotonic_increasing
    
    # 验证数值正确
    assert df["close"].iloc[0] == 102
    assert df["volume"].iloc[-1] == 1500
