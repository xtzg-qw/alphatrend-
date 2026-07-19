from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum

class SignalType(Enum):
    """交易信号类型"""
    LONG_OPEN = "long_open"    # 开多
    SHORT_OPEN = "short_open"  # 开空
    LONG_CLOSE = "long_close"  # 平多
    SHORT_CLOSE = "short_close" # 平空
    HOLD = "hold"              # 无操作

@dataclass
class Signal:
    """交易信号对象"""
    symbol: str
    signal_type: SignalType
    price: float  # 信号触发价格
    volume: int = 0  # 信号手数，由头寸模块填充

class BaseStrategy(ABC):
    """策略基类，所有策略必须继承实现"""

    def __init__(self, symbol: str):
        self.symbol = symbol
        self.position = 0  # 当前持仓：正数多仓，负数空仓，0空仓

    @abstractmethod
    def on_bar(self, bar: dict) -> Signal:
        """
        逐根K线回调函数，策略核心逻辑
        :param bar: 单根K线字典，包含trade_date, open, high, low, close等
        :return: 交易信号
        """
        pass
