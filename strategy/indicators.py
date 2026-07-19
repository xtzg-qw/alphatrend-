import pandas as pd
import numpy as np

def calc_tr(high: pd.Series, low: pd.Series, close: pd.Series) -> pd.Series:
    """计算真实波幅 True Range"""
    prev_close = close.shift(1)
    tr1 = high - low
    tr2 = abs(high - prev_close)
    tr3 = abs(low - prev_close)
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    tr.iloc[0] = np.nan
    return tr

def calc_atr(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> pd.Series:
    """
    计算平均真实波幅 ATR
    采用Wilder平滑算法，和主流交易软件结果一致
    """
    tr = calc_tr(high, low, close)
    atr = tr.ewm(alpha=1/period, adjust=False).mean()
    atr.iloc[:period-1] = np.nan
    return atr

def calc_donchian_channel(high: pd.Series, low: pd.Series, period: int) -> pd.DataFrame:
    """
    计算唐奇安通道
    返回上轨(period周期最高价)、下轨(period周期最低价)
    """
    upper = high.rolling(window=period).max()
    lower = low.rolling(window=period).min()
    mid = (upper + lower) / 2
    return pd.DataFrame({
        "upper": upper,
        "mid": mid,
        "lower": lower
    })
