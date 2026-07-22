<p align="center">
  <img src="https://img.shields.io/badge/status-active-brightgreen" alt="Status">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License">
  <img src="https://img.shields.io/badge/python-3.10+-blue" alt="Python">
</p>

# AlphaTrend 📈

> 智能趋势追踪与 Alpha 因子挖掘框架  
> Intelligent Trend Tracking & Alpha Factor Mining Framework

---

## 🎯 项目简介 | Overview

**AlphaTrend** 是一个面向量化金融的趋势分析与 Alpha 因子挖掘工具，旨在帮助研究者和交易员：

- 🔍 **发现市场趋势** — 实时追踪多资产价格走势，识别趋势拐点
- 🧠 **Alpha 因子挖掘** — 自动化生成和回测 Alpha 因子，筛选有效信号
- ⚡ **高性能回测** — 快速验证策略表现，支持多参数组合优化
- 📊 **可视化分析** — 直观展示因子表现、收益曲线和风险指标

---

## 📦 功能特性 | Features

- [x] 多数据源接入（支持 CSV、API、数据库）
- [x] 趋势检测算法（移动平均、突破、动量等）
- [x] Alpha 因子自动生成与评估
- [x] IC / IR 分析
- [x] 分层回测（分层收益、换手率等）
- [x] 策略组合优化
- [ ] 实时交易信号推送（开发中）

---

## 🚀 快速开始 | Quick Start

### 环境要求 | Prerequisites

- Python 3.10+
- pip / conda

### 安装 | Installation

```bash
# 克隆仓库
git clone https://github.com/xtzg-qw/alphatrend-.git
cd alphatrend-

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt
```

### 基础用法 | Basic Usage

```python
from alphatrend import TrendAnalyzer, AlphaMiner

# 加载数据
analyzer = TrendAnalyzer(data)

# 检测趋势
trends = analyzer.detect(method='momentum', window=20)

# 挖掘 Alpha 因子
miner = AlphaMiner(data)
factors = miner.mine(trends)

# 回测评估
results = miner.backtest(factors)
print(results.summary())
```

---

## 📁 项目结构 | Project Structure

```
alphatrend-/
├── alphatrend/            # 核心代码
│   ├── __init__.py
│   ├── analyzer.py        # 趋势分析模块
│   ├── factors.py         # 因子挖掘模块
│   ├── backtest.py        # 回测引擎
│   └── utils.py           # 工具函数
├── data/                  # 数据目录
├── tests/                 # 测试
├── examples/              # 示例 Notebook
├── requirements.txt       # 依赖
├── setup.py               # 安装配置
└── README.md
```

---

## 🧪 运行测试 | Run Tests

```bash
pytest tests/
```

---

## 🤝 贡献指南 | Contributing

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

---

## 📄 许可证 | License

本项目基于 MIT License 开源。详见 [LICENSE](LICENSE) 文件。

---

## ⭐ Star History

如果这个项目对你有帮助，请给一个 ⭐ Star！

<p align="center">
  <b>📧 Contact:</b> <a href="https://github.com/xtzg-qw">@xtzg-qw</a>
</p>
