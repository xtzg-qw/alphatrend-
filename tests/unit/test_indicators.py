import pandas as pd
import numpy as np
from strategy.indicators import calc_tr, calc_atr, calc_donchian_channel
import pytest

# 构造测试用K线数据
@pytest.fixture
def test_bar_data():
    data = {
        "high": [10, 12, 11, 14, 13, 15, 16, 14, 17, 18],
        "low": [8, 9, 10, 11, 12, 13, 14, 12, 15, 16],
        "close": [9, 11, 10, 13, 12, 14, 15, 13, 16, 17]
    }
    return pd.DataFrame(data)

def test_tr_calculation(test_bar_data):
    """测试TR计算正确性"""
    tr = calc_tr(test_bar_data["high"], test_bar_data["low"], test_bar_data["close"])
    # 第一根K线没有前收盘价，TR为NaN
    assert pd.isna(tr.iloc[0])
    # 第二根K线：max(12-9, |12-9|, |9-9|) = 3
    assert abs(tr.iloc[1] - 3.0) < 1e-6

def test_atr_calculation(test_bar_data):
    """测试ATR计算正确性"""
    atr = calc_atr(test_bar_data["high"], test_bar_data["low"], test_bar_data["close"], period=3)
    # 前period-1根为NaN
    assert pd.isna(atr.iloc[0])
    assert pd.isna(atr.iloc[1])
    # 第三根开始有值，验证平滑计算逻辑
    assert not pd.isna(atr.iloc[2])
    assert atr.iloc[-1] > 0

def test_donchian_channel(test_bar_data):
    """测试唐奇安通道计算正确性"""
    dc = calc_donchian_channel(test_bar_data["high"], test_bar_data["low"], period=3)
    # 前2根为NaN
    assert pd.isna(dc["upper"].iloc[1])
    # 第3根上轨是前3天最高价：max(10,12,11)=12
    assert abs(dc["upper"].iloc[2] - 12.0) < 1e-6
    # 第3根下轨是前3天最低价：min(8,9,10)=8
    assert abs(dc["lower"].iloc[2] - 8.0) < 1e-6
    # 中轨是上下轨均值
    assert abs(dc["mid"].iloc[2] - 10.0) < 1e-6
