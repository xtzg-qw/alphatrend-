import pytest
from strategy.donchian_trend import DonchianTrendStrategy
from strategy.base import SignalType

@pytest.fixture
def strategy():
    """初始化策略实例，用小周期方便测试"""
    return DonchianTrendStrategy(symbol="RB2501", period=5, exit_period=3, atr_period=3, atr_multiplier=2)

def test_no_signal_when_insufficient_data(strategy):
    """测试数据不足时不生成信号"""
    bar = {"high": 100, "low": 98, "close": 99}
    for _ in range(4):
        signal = strategy.on_bar(bar)
        assert signal.signal_type == SignalType.HOLD

def test_long_open_signal(strategy):
    """测试突破上轨开多信号"""
    # 先喂5根K线填满周期
    prices = [100, 102, 101, 103, 105]
    for p in prices:
        bar = {"high": p + 1, "low": p - 1, "close": p}
        signal = strategy.on_bar(bar)
    
    # 第6根突破新高，触发开多
    bar = {"high": 110, "low": 104, "close": 108}
    signal = strategy.on_bar(bar)
    assert signal.signal_type == SignalType.LONG_OPEN
    assert strategy.position == 1

def test_long_close_signal(strategy):
    """测试多单离场信号"""
    # 先开仓
    prices = [100, 102, 101, 103, 105, 108]
    for p in prices:
        bar = {"high": p + 1, "low": p - 1, "close": p}
        strategy.on_bar(bar)
    assert strategy.position == 1

    # 连续下跌触发离场
    for p in [107, 106, 102]:
        bar = {"high": p + 1, "low": p - 1, "close": p}
        signal = strategy.on_bar(bar)

    assert signal.signal_type == SignalType.LONG_CLOSE
    assert strategy.position == 0

def test_stop_loss(strategy):
    """测试止损触发"""
    # 先开多
    prices = [100, 102, 101, 103, 105, 108]
    for p in prices:
        bar = {"high": p + 1, "low": p - 1, "close": p}
        strategy.on_bar(bar)
    assert strategy.position == 1

    # 大幅下跌触发止损
    bar = {"high": 105, "low": 95, "close": 96}
    signal = strategy.on_bar(bar)
    assert signal.signal_type == SignalType.LONG_CLOSE
    assert strategy.position == 0
