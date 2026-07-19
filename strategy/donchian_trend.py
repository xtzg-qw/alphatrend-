import pandas as pd
from strategy.base import BaseStrategy, Signal, SignalType
from strategy.indicators import calc_atr, calc_donchian_channel
from config.settings import settings

class DonchianTrendStrategy(BaseStrategy):
    """
    唐奇安通道趋势跟踪策略
    逻辑：
    1. 收盘价突破N日新高 → 开多
    2. 收盘价跌破N日新低 → 开空
    3. 反向突破M日高低点 → 平仓
    4. ATR动态止损
    """

    def __init__(
        self,
        symbol: str,
        period: int = None,
        exit_period: int = None,
        atr_period: int = None,
        atr_multiplier: float = None
    ):
        super().__init__(symbol)
        self.period = period or settings.default_donchian_period
        self.exit_period = exit_period or 10  # 默认离场周期10
        self.atr_period = atr_period or settings.default_atr_period
        self.atr_multiplier = atr_multiplier or settings.default_atr_multiplier

        # 缓存历史K线，用于计算指标
        self.high_list = []
        self.low_list = []
        self.close_list = []

        # 止损价
        self.long_stop_price = 0.0
        self.short_stop_price = 0.0

    def _update_price_cache(self, bar: dict):
        """更新价格缓存"""
        self.high_list.append(bar["high"])
        self.low_list.append(bar["low"])
        self.close_list.append(bar["close"])

    def on_bar(self, bar: dict) -> Signal:
        """逐根K线处理，生成交易信号"""
        self._update_price_cache(bar)

        # 数据不足，不生成信号
        if len(self.close_list) < self.period:
            return Signal(self.symbol, SignalType.HOLD, bar["close"])

        # 转换为Series计算指标
        high_s = pd.Series(self.high_list)
        low_s = pd.Series(self.low_list)
        close_s = pd.Series(self.close_list)

        # 计算唐奇安通道和ATR
        dc = calc_donchian_channel(high_s, low_s, self.period)
        exit_dc = calc_donchian_channel(high_s, low_s, self.exit_period)
        atr = calc_atr(high_s, low_s, close_s, self.atr_period)

        current_upper = dc["upper"].iloc[-1]
        current_lower = dc["lower"].iloc[-1]
        exit_upper = exit_dc["upper"].iloc[-1]
        exit_lower = exit_dc["lower"].iloc[-1]
        current_atr = atr.iloc[-1]
        current_price = bar["close"]

        # 无持仓：判断开仓信号
        if self.position == 0:
            if current_price > current_upper:
                # 突破上轨，开多
                self.position = 1
                self.long_stop_price = current_price - self.atr_multiplier * current_atr
                return Signal(self.symbol, SignalType.LONG_OPEN, current_price)
            elif current_price < current_lower:
                # 跌破下轨，开空
                self.position = -1
                self.short_stop_price = current_price + self.atr_multiplier * current_atr
                return Signal(self.symbol, SignalType.SHORT_OPEN, current_price)

        # 持有多单：判断平仓/止损
        elif self.position > 0:
            # 止损检查
            if current_price <= self.long_stop_price:
                self.position = 0
                return Signal(self.symbol, SignalType.LONG_CLOSE, current_price)
            # 离场信号
            if current_price <= exit_lower:
                self.position = 0
                return Signal(self.symbol, SignalType.LONG_CLOSE, current_price)
            # 移动止损更新
            new_stop = current_price - self.atr_multiplier * current_atr
            if new_stop > self.long_stop_price:
                self.long_stop_price = new_stop

        # 持有空单：判断平仓/止损
        elif self.position < 0:
            # 止损检查
            if current_price >= self.short_stop_price:
                self.position = 0
                return Signal(self.symbol, SignalType.SHORT_CLOSE, current_price)
            # 离场信号
            if current_price >= exit_upper:
                self.position = 0
                return Signal(self.symbol, SignalType.SHORT_CLOSE, current_price)
            # 移动止损更新
            new_stop = current_price + self.atr_multiplier * current_atr
            if new_stop < self.short_stop_price:
                self.short_stop_price = new_stop

        return Signal(self.symbol, SignalType.HOLD, current_price)
