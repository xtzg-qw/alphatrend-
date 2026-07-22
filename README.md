<p align="center">
  <h1>📈 AlphaTrend</h1>
  <p><strong>唐奇安通道趋势跟踪量化交易系统</strong></p>
  <img src="https://img.shields.io/badge/python-3.10+-blue" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/status-active-brightgreen" alt="Status">
</p>

---

## 项目简介

**AlphaTrend** 是一个基于 **唐奇安通道（Donchian Channel）** 的趋势跟踪量化交易系统。通过价格突破 N 日最高/最低点生成交易信号，结合 **ATR 动态止损** 控制风险。

### 核心策略逻辑

| 步骤 | 条件 | 动作 |
|---|---|---|
| 开多 | 收盘价突破 N 日最高价 | `LONG_OPEN` |
| 开空 | 收盘价跌破 N 日最低价 | `SHORT_OPEN` |
| 平仓 | 反向突破 M 日高低点 | `LONG_CLOSE` / `SHORT_CLOSE` |
| 止损 | 触及 ATR × 倍数的动态止损线 | 强制平仓 |
| 移动止损 | 盈利后止损线沿有利方向移动 | 锁定利润 |

---

## 技术栈

| 组件 | 技术选型 | 用途 |
|---|---|---|
| 🐍 语言 | Python 3.10+ | 核心策略与数据处理 |
| 📊 数据计算 | Pandas, NumPy | K线指标计算 |
| ⚙️ 配置管理 | Pydantic-settings | 多环境配置，支持 `.env` |
| 🗄️ 行情存储 | ClickHouse | 海量K线数据快速查询 |
| 🗄️ 元数据存储 | PostgreSQL | 交易记录、账户信息 |
| 🚀 缓存 | Redis | 实时信号与状态缓存 |
| 🐳 开发环境 | Docker Compose | 一键启动 PG + CH + Redis |
| 🧪 测试 | pytest + pytest-cov | 单元测试 + 覆盖率 |
| 📈 可视化 | Plotly | 策略回测结果图表 |

---

## 快速开始

### 前置条件

- Python 3.10+
- Docker & Docker Compose（用于本地数据库）

### 1. 克隆仓库

```bash
git clone https://github.com/xtzg-qw/alphatrend-.git
cd alphatrend-
```

### 2. 启动数据库

```bash
docker-compose -f deploy/docker-compose.dev.yml up -d
```

这会启动三个服务：

| 服务 | 端口 | 说明 |
|---|---|---|
| `alphatrend-pg` | `5432` | PostgreSQL |
| `alphatrend-ch` | `8123` / `9000` | ClickHouse |
| `alphatrend-redis` | `6379` | Redis |

### 3. 安装 Python 依赖

```bash
python -m venv venv
venv\Scripts\activate     # Windows
# source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

### 4. 配置环境变量

复制并编辑 `.env` 文件（可选，配置有默认值）：

```bash
cp .env.example .env   # 如有模板文件
```

默认配置在 `config/settings.py` 中，可按需覆盖。

### 5. 运行测试

```bash
pytest tests/ -v
```

---

## 项目结构

```
alphatrend-/
├── config/
│   └── settings.py              # 全局配置（Pydantic-settings）
├── data/
│   ├── db/
│   │   ├── ch_client.py         # ClickHouse 客户端
│   │   ├── pg_client.py         # PostgreSQL 客户端
│   │   └── redis_client.py      # Redis 客户端
│   └── loader/
│       └── bar_loader.py        # K线数据加载器
├── strategy/
│   ├── base.py                  # 策略基类 + 信号定义
│   ├── donchian_trend.py        # 唐奇安通道趋势策略
│   └── indicators.py            # 技术指标（ATR, Donchian Channel）
├── deploy/
│   └── docker-compose.dev.yml   # 本地开发环境
├── tests/
│   └── unit/                    # 单元测试
├── requirements.txt
├── conftest.py                  # pytest 配置
└── README.md
```

---

## 策略可配置参数

| 参数 | 默认值 | 说明 |
|---|---|---|
| `default_donchian_period` | 20 | 唐奇安通道突破周期 |
| `default_atr_period` | 14 | ATR 计算周期 |
| `default_atr_multiplier` | 2.0 | ATR 止损倍数 |
| `default_risk_per_trade` | 0.01 | 单笔风险比例 1% |
| `max_position_ratio` | 0.5 | 最大总持仓敞口 50% |
| `max_daily_drawdown` | 0.03 | 单日最大回撤熔断 3% |
| `max_total_drawdown` | 0.15 | 总最大回撤熔断 15% |

---

## 使用示例

```python
from strategy.donchian_trend import DonchianTrendStrategy
from data.loader.bar_loader import BarLoader

# 加载历史K线数据
loader = BarLoader()
bars = loader.load_daily_bars("rb888", "2024-01-01", "2024-12-31")

# 初始化策略
strategy = DonchianTrendStrategy(
    symbol="rb888",
    period=20,
    atr_multiplier=2.0
)

# 逐根K线执行
for _, bar in bars.iterrows():
    signal = strategy.on_bar(bar.to_dict())
    print(f"{bar['trade_date']} → {signal.signal_type.value} @ {signal.price}")
```

---

## 测试

```bash
# 运行全部测试
pytest tests/ -v

# 生成覆盖率报告
pytest tests/ --cov=. --cov-report=html
```

---

## 许可证

MIT License © [xtzg-qw](https://github.com/xtzg-qw)
