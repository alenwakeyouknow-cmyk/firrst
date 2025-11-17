# 🚀 ETH加密货币 & 美股量化交易完整教学系统

> 从入门到精通：技术分析 + 基本面分析 + 编程量化 | 全球顶尖资源整合

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

## 📋 目录

- [系统简介](#系统简介)
- [学习路径](#学习路径)
- [课程模块](#课程模块)
- [快速开始](#快速开始)
- [技术栈](#技术栈)
- [贡献指南](#贡献指南)

## 🎯 系统简介

这是一个涵盖**加密货币(ETH)**和**美股**的全方位量化交易教学系统，整合了全球最权威的学习资源和实战经验。

### 核心特色

- ✅ **系统性**：从零基础到高级策略的完整学习路径
- ✅ **实战性**：真实代码示例和可运行的量化策略
- ✅ **权威性**：精选全球顶尖机构和专家的教学资源
- ✅ **全面性**：技术面 + 基本面 + 量化编程三位一体
- ✅ **更新性**：跟踪最新市场动态和技术发展

### 适用人群

- 🔰 **初学者**：零基础想进入量化交易领域
- 📊 **交易员**：想系统学习技术和基本面分析
- 💻 **程序员**：想将编程能力应用到金融市场
- 🎓 **学生/研究者**：对金融科技感兴趣的学习者
- 🏢 **机构从业者**：想提升量化交易技能

## 🗺️ 学习路径

```
阶段1: 基础入门 (1-2个月)
├── 金融市场基础
├── 区块链和加密货币原理
├── 美股市场结构
└── Python编程基础

阶段2: 技术分析 (2-3个月)
├── K线图和形态识别
├── 技术指标 (MA, MACD, RSI等)
├── 支撑阻力和趋势线
└── 技术分析编程实现

阶段3: 基本面分析 (2-3个月)
├── 美股财务报表分析
├── ETH链上数据分析
├── 宏观经济分析
└── 估值模型

阶段4: 量化编程 (3-4个月)
├── 数据获取和清洗
├── 回测框架搭建
├── 策略开发
└── 风险管理

阶段5: 高级策略 (持续学习)
├── 机器学习应用
├── 高频交易策略
├── 套利策略
└── 投资组合优化
```

## 📚 课程模块

### [1. ETH加密货币交易](./courses/01-crypto-trading/README.md)
- 区块链基础
- 以太坊技术原理
- 链上数据分析
- DeFi生态系统
- 加密货币交易策略

### [2. 美股交易](./courses/02-stock-trading/README.md)
- 美股市场结构
- 交易机制和规则
- 股票分类和板块
- 财务报表分析
- 美股交易策略

### [3. 技术分析](./courses/03-technical-analysis/README.md)
- 图表基础
- 技术指标详解
- 形态识别
- 量价关系
- 多周期分析

### [4. 基本面分析](./courses/04-fundamental-analysis/README.md)
- 财务报表解读
- 估值方法
- 行业分析
- 宏观经济
- 链上基本面

### [5. 编程基础](./courses/05-programming/README.md)
- Python基础
- 数据分析库 (Pandas, NumPy)
- 可视化 (Matplotlib, Plotly)
- API接口使用
- 数据库操作

### [6. 量化交易](./courses/06-quantitative-trading/README.md)
- 量化策略开发
- 回测系统
- 风险管理
- 实盘交易
- 绩效评估

### [7. 机器学习应用](./courses/07-machine-learning/README.md)
- 特征工程
- 预测模型
- 深度学习
- 强化学习
- 模型评估

### [8. 实战项目](./projects/README.md)
- 完整策略示例
- 真实案例分析
- 开源量化框架
- 交易系统搭建

## 🚀 快速开始

### 环境配置

```bash
# 克隆项目
git clone https://github.com/your-repo/crypto-stock-quant-system.git
cd crypto-stock-quant-system

# 安装依赖
pip install -r requirements.txt

# 或使用conda
conda env create -f environment.yml
conda activate quant-trading
```

### 第一个策略

```python
# 简单的双均线策略示例
import pandas as pd
import numpy as np
from backtesting import Backtest, Strategy

class DualMAStrategy(Strategy):
    # 定义参数
    fast_period = 20
    slow_period = 50

    def init(self):
        # 计算快慢均线
        self.ma_fast = self.I(lambda x: pd.Series(x).rolling(self.fast_period).mean(), self.data.Close)
        self.ma_slow = self.I(lambda x: pd.Series(x).rolling(self.slow_period).mean(), self.data.Close)

    def next(self):
        # 交易逻辑
        if self.ma_fast[-1] > self.ma_slow[-1]:
            if not self.position:
                self.buy()
        elif self.ma_fast[-1] < self.ma_slow[-1]:
            if self.position:
                self.position.close()

# 运行回测
# 查看 projects/01-basic-strategies/ 了解完整代码
```

## 🛠️ 技术栈

### 数据获取
- **加密货币**: CCXT, Binance API, CoinGecko API
- **美股**: yfinance, Alpha Vantage, Polygon.io, IEX Cloud
- **链上数据**: Etherscan API, The Graph, Dune Analytics

### 数据分析
- **核心库**: Pandas, NumPy, SciPy
- **技术指标**: TA-Lib, pandas-ta
- **统计分析**: statsmodels, scikit-learn

### 可视化
- **图表**: Matplotlib, Plotly, Seaborn
- **交互式**: Dash, Streamlit
- **交易图表**: mplfinance, lightweight-charts

### 回测框架
- **Python**: Backtrader, Zipline, VectorBT, Backtesting.py
- **专业**: QuantConnect, Quantopian (归档但有教学价值)

### 机器学习
- **传统ML**: scikit-learn, XGBoost, LightGBM
- **深度学习**: TensorFlow, PyTorch, Keras
- **时间序列**: Prophet, LSTM, Transformer

### 实盘交易
- **加密货币**: Binance, Coinbase Pro, Kraken
- **美股**: Alpaca, Interactive Brokers, TD Ameritrade

## 📖 顶级学习资源

### 在线课程平台
- [Coursera - 金融市场](https://www.coursera.org/learn/financial-markets-global)
- [edX - 区块链基础](https://www.edx.org/learn/blockchain)
- [Udacity - AI for Trading](https://www.udacity.com/course/ai-for-trading--nd880)
- [QuantInsti - 算法交易](https://www.quantinsti.com/)

### 书籍推荐
详见 [resources/books.md](./resources/books.md)

### 网站和博客
详见 [resources/websites.md](./resources/websites.md)

### 论文和研究
详见 [resources/papers.md](./resources/papers.md)

## 📁 项目结构

```
crypto-stock-quant-system/
├── courses/                    # 课程内容
│   ├── 01-crypto-trading/     # 加密货币交易
│   ├── 02-stock-trading/      # 美股交易
│   ├── 03-technical-analysis/ # 技术分析
│   ├── 04-fundamental-analysis/ # 基本面分析
│   ├── 05-programming/        # 编程基础
│   ├── 06-quantitative-trading/ # 量化交易
│   └── 07-machine-learning/   # 机器学习
├── projects/                   # 实战项目
│   ├── 01-basic-strategies/   # 基础策略
│   ├── 02-advanced-strategies/ # 高级策略
│   └── 03-ml-strategies/      # 机器学习策略
├── resources/                  # 学习资源
│   ├── books.md               # 书籍推荐
│   ├── websites.md            # 网站资源
│   ├── papers.md              # 学术论文
│   ├── tools.md               # 工具清单
│   └── datasets.md            # 数据集
├── tools/                      # 实用工具
│   ├── data-fetchers/         # 数据获取工具
│   ├── indicators/            # 技术指标库
│   └── backtesting/           # 回测工具
├── notebooks/                  # Jupyter教学笔记
├── docs/                       # 详细文档
├── tests/                      # 测试代码
├── requirements.txt            # Python依赖
├── environment.yml             # Conda环境
└── README.md                   # 本文件
```

## 🤝 贡献指南

我们欢迎所有形式的贡献！

- 🐛 报告bug
- 💡 提出新功能建议
- 📝 改进文档
- 🔧 提交代码
- 📚 分享学习资源

详见 [CONTRIBUTING.md](./CONTRIBUTING.md)

## ⚠️ 免责声明

本项目仅供教育和学习目的。投资有风险，交易需谨慎。

- 所有策略和示例代码仅用于教学演示
- 不构成任何投资建议
- 实盘交易前请充分测试和评估风险
- 作者不对任何投资损失负责

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](./LICENSE) 文件

## 📞 联系方式

- 问题反馈: [GitHub Issues](https://github.com/your-repo/issues)
- 讨论交流: [GitHub Discussions](https://github.com/your-repo/discussions)
- 邮件: your-email@example.com

---

⭐ 如果这个项目对你有帮助，请给我们一个星标！

**开始你的量化交易之旅** → [选择你的学习路径](./docs/learning-paths.md)
