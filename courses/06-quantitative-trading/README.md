# 💹 量化交易完整教程

## 目录

1. [量化交易概述](#1-量化交易概述)
2. [数据获取与处理](#2-数据获取与处理)
3. [策略开发](#3-策略开发)
4. [回测系统](#4-回测系统)
5. [风险管理](#5-风险管理)
6. [实盘交易](#6-实盘交易)
7. [绩效评估](#7-绩效评估)

---

## 1. 量化交易概述

### 1.1 什么是量化交易?

量化交易是使用数学模型和计算机算法来识别交易机会并执行交易的方法。

**核心优势:**
- ✅ 消除情绪影响
- ✅ 可回测验证
- ✅ 系统化执行
- ✅ 处理大量数据
- ✅ 24/7自动运行

### 1.2 量化交易类型

#### 按频率分类
1. **高频交易 (HFT)**: 毫秒级
2. **日内交易 (Intraday)**: 分钟到小时
3. **波段交易 (Swing)**: 天到周
4. **趋势跟踪 (Trend)**: 周到月

#### 按策略分类
1. **统计套利**: 价格偏差
2. **市场微观结构**: 订单流
3. **事件驱动**: 新闻、财报
4. **机器学习**: AI预测

### 1.3 学习资源

#### 📚 必读书籍
- **《量化交易》** by Ernest Chan
  - 实战导向
  - Python实现
  - [Amazon链接](https://www.amazon.com/Quantitative-Trading-Build-Algorithmic-Business/dp/1119800064)

- **《算法交易与DMA》** by Barry Johnson
  - 机构级交易
  - 市场微观结构

- **《Advances in Financial Machine Learning》** by Marcos López de Prado
  - 现代机器学习方法
  - 高级技巧

#### 🎓 在线课程
- **QuantInsti - EPAT**
  - [链接](https://www.quantinsti.com/epat)
  - 专业量化交易认证

- **Coursera - 机器学习交易**
  - [Georgia Tech课程](https://www.coursera.org/specializations/machine-learning-trading)

---

## 2. 数据获取与处理

### 2.1 数据源

#### 免费数据源
```python
# yfinance - Yahoo Finance
import yfinance as yf

# 获取历史数据
data = yf.download('AAPL', start='2020-01-01', end='2023-12-31')

# 获取多个股票
tickers = ['AAPL', 'GOOGL', 'MSFT']
data = yf.download(tickers, start='2020-01-01')
```

```python
# pandas_datareader
import pandas_datareader as pdr

# 从不同数据源获取
df = pdr.get_data_yahoo('AAPL', start='2020-01-01')
```

#### 加密货币数据
```python
# CCXT - 加密货币交易所
import ccxt

exchange = ccxt.binance()
ohlcv = exchange.fetch_ohlcv('BTC/USDT', '1h', limit=100)

import pandas as pd
df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
```

#### 专业数据源 (付费)
- **Alpha Vantage**: [alphavantage.co](https://www.alphavantage.co/)
- **Polygon.io**: 实时和历史数据
- **IEX Cloud**: 高质量美股数据
- **Quandl**: 另类数据

### 2.2 数据清洗

```python
import pandas as pd
import numpy as np

def clean_price_data(df):
    """
    清洗价格数据
    """
    # 删除重复
    df = df.drop_duplicates()

    # 处理缺失值
    df = df.dropna()

    # 异常值检测 (使用IQR方法)
    Q1 = df['close'].quantile(0.25)
    Q3 = df['close'].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    df = df[(df['close'] >= lower_bound) & (df['close'] <= upper_bound)]

    # 向前填充小的缺口
    df = df.fillna(method='ffill', limit=3)

    return df
```

### 2.3 特征工程

```python
def add_technical_features(df):
    """
    添加技术指标特征
    """
    # 移动平均
    df['SMA_20'] = df['close'].rolling(20).mean()
    df['SMA_50'] = df['close'].rolling(50).mean()

    # 波动率
    df['returns'] = df['close'].pct_change()
    df['volatility'] = df['returns'].rolling(20).std()

    # RSI
    delta = df['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))

    # MACD
    exp1 = df['close'].ewm(span=12, adjust=False).mean()
    exp2 = df['close'].ewm(span=26, adjust=False).mean()
    df['MACD'] = exp1 - exp2
    df['Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()

    # 布林带
    df['BB_middle'] = df['close'].rolling(20).mean()
    df['BB_std'] = df['close'].rolling(20).std()
    df['BB_upper'] = df['BB_middle'] + 2 * df['BB_std']
    df['BB_lower'] = df['BB_middle'] - 2 * df['BB_std']

    return df
```

---

## 3. 策略开发

### 3.1 策略框架

```python
class TradingStrategy:
    """
    交易策略基类
    """
    def __init__(self, data, initial_capital=100000):
        self.data = data
        self.initial_capital = initial_capital
        self.positions = []
        self.cash = initial_capital
        self.equity = initial_capital

    def generate_signals(self):
        """生成交易信号 - 子类实现"""
        raise NotImplementedError

    def execute_trades(self):
        """执行交易 - 子类实现"""
        raise NotImplementedError

    def calculate_returns(self):
        """计算收益"""
        self.data['returns'] = self.data['close'].pct_change()
        self.data['strategy_returns'] = self.data['signal'].shift(1) * self.data['returns']
        self.data['cumulative_returns'] = (1 + self.data['strategy_returns']).cumprod()
        return self.data
```

### 3.2 双均线策略完整实现

```python
class DualMovingAverageStrategy(TradingStrategy):
    """
    双均线交易策略
    """
    def __init__(self, data, fast_period=20, slow_period=50, initial_capital=100000):
        super().__init__(data, initial_capital)
        self.fast_period = fast_period
        self.slow_period = slow_period

    def generate_signals(self):
        """生成交易信号"""
        # 计算均线
        self.data['MA_fast'] = self.data['close'].rolling(self.fast_period).mean()
        self.data['MA_slow'] = self.data['close'].rolling(self.slow_period).mean()

        # 生成信号
        self.data['signal'] = 0
        self.data.loc[self.data['MA_fast'] > self.data['MA_slow'], 'signal'] = 1
        self.data.loc[self.data['MA_fast'] < self.data['MA_slow'], 'signal'] = -1

        # 仅在信号变化时交易
        self.data['positions'] = self.data['signal'].diff()

        return self.data

    def plot_strategy(self):
        """可视化策略"""
        import matplotlib.pyplot as plt

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(15, 10), sharex=True)

        # 价格和均线
        ax1.plot(self.data.index, self.data['close'], label='Price', alpha=0.7)
        ax1.plot(self.data.index, self.data['MA_fast'], label=f'MA{self.fast_period}')
        ax1.plot(self.data.index, self.data['MA_slow'], label=f'MA{self.slow_period}')

        # 买卖信号
        buy_signals = self.data[self.data['positions'] == 2]
        sell_signals = self.data[self.data['positions'] == -2]

        ax1.scatter(buy_signals.index, buy_signals['close'],
                   marker='^', color='g', s=100, label='Buy')
        ax1.scatter(sell_signals.index, sell_signals['close'],
                   marker='v', color='r', s=100, label='Sell')

        ax1.set_ylabel('Price')
        ax1.legend()
        ax1.grid(True)

        # 累计收益
        ax2.plot(self.data.index, self.data['cumulative_returns'], label='Strategy')
        ax2.axhline(y=1, color='r', linestyle='--', alpha=0.5)
        ax2.set_ylabel('Cumulative Returns')
        ax2.set_xlabel('Date')
        ax2.legend()
        ax2.grid(True)

        plt.tight_layout()
        plt.show()
```

### 3.3 均值回归策略

```python
class MeanReversionStrategy(TradingStrategy):
    """
    布林带均值回归策略
    """
    def __init__(self, data, window=20, num_std=2, initial_capital=100000):
        super().__init__(data, initial_capital)
        self.window = window
        self.num_std = num_std

    def generate_signals(self):
        """生成交易信号"""
        # 布林带
        self.data['MA'] = self.data['close'].rolling(self.window).mean()
        self.data['STD'] = self.data['close'].rolling(self.window).std()
        self.data['upper_band'] = self.data['MA'] + self.num_std * self.data['STD']
        self.data['lower_band'] = self.data['MA'] - self.num_std * self.data['STD']

        # Z-score
        self.data['z_score'] = (self.data['close'] - self.data['MA']) / self.data['STD']

        # 信号
        self.data['signal'] = 0
        self.data.loc[self.data['z_score'] < -1.5, 'signal'] = 1  # 超卖买入
        self.data.loc[self.data['z_score'] > 1.5, 'signal'] = -1  # 超买卖出
        self.data.loc[abs(self.data['z_score']) < 0.5, 'signal'] = 0  # 平仓

        return self.data
```

### 3.4 动量策略

```python
class MomentumStrategy(TradingStrategy):
    """
    动量交易策略
    """
    def __init__(self, data, lookback=60, initial_capital=100000):
        super().__init__(data, initial_capital)
        self.lookback = lookback

    def generate_signals(self):
        """生成交易信号"""
        # 计算动量
        self.data['momentum'] = self.data['close'] / self.data['close'].shift(self.lookback) - 1

        # 信号
        self.data['signal'] = 0
        self.data.loc[self.data['momentum'] > 0, 'signal'] = 1  # 正动量买入
        self.data.loc[self.data['momentum'] < 0, 'signal'] = -1  # 负动量卖出

        return self.data
```

---

## 4. 回测系统

### 4.1 使用Backtrader

```python
import backtrader as bt

class MyStrategy(bt.Strategy):
    params = (
        ('fast_period', 20),
        ('slow_period', 50),
    )

    def __init__(self):
        # 计算均线
        self.ma_fast = bt.indicators.SMA(self.data.close, period=self.params.fast_period)
        self.ma_slow = bt.indicators.SMA(self.data.close, period=self.params.slow_period)

        # 交叉信号
        self.crossover = bt.indicators.CrossOver(self.ma_fast, self.ma_slow)

    def next(self):
        if not self.position:
            if self.crossover > 0:  # 金叉
                self.buy()
        else:
            if self.crossover < 0:  # 死叉
                self.close()

    def notify_order(self, order):
        if order.status in [order.Completed]:
            if order.isbuy():
                self.log(f'BUY EXECUTED, Price: {order.executed.price:.2f}')
            else:
                self.log(f'SELL EXECUTED, Price: {order.executed.price:.2f}')

    def log(self, txt):
        dt = self.datas[0].datetime.date(0)
        print(f'{dt.isoformat()} {txt}')

# 运行回测
cerebro = bt.Cerebro()
cerebro.addstrategy(MyStrategy)

# 添加数据
data = bt.feeds.PandasData(dataname=df)
cerebro.adddata(data)

# 设置初始资金
cerebro.broker.setcash(100000.0)

# 设置手续费
cerebro.broker.setcommission(commission=0.001)

# 运行
print('Starting Portfolio Value: %.2f' % cerebro.broker.getvalue())
cerebro.run()
print('Final Portfolio Value: %.2f' % cerebro.broker.getvalue())

# 绘图
cerebro.plot()
```

### 4.2 自定义回测引擎

```python
class Backtest:
    """
    简单的回测引擎
    """
    def __init__(self, data, strategy, initial_capital=100000, commission=0.001):
        self.data = data.copy()
        self.strategy = strategy
        self.initial_capital = initial_capital
        self.commission = commission
        self.positions = []
        self.trades = []

    def run(self):
        """运行回测"""
        cash = self.initial_capital
        holdings = 0
        equity_curve = []

        for i in range(len(self.data)):
            current_price = self.data.iloc[i]['close']
            signal = self.data.iloc[i]['signal']

            # 执行交易
            if signal == 1 and holdings == 0:  # 买入信号
                shares = int(cash / current_price)
                cost = shares * current_price * (1 + self.commission)
                if cost <= cash:
                    cash -= cost
                    holdings = shares
                    self.trades.append({
                        'date': self.data.index[i],
                        'type': 'BUY',
                        'price': current_price,
                        'shares': shares,
                        'cash': cash
                    })

            elif signal == -1 and holdings > 0:  # 卖出信号
                proceeds = holdings * current_price * (1 - self.commission)
                cash += proceeds
                self.trades.append({
                    'date': self.data.index[i],
                    'type': 'SELL',
                    'price': current_price,
                    'shares': holdings,
                    'cash': cash
                })
                holdings = 0

            # 记录权益曲线
            equity = cash + holdings * current_price
            equity_curve.append(equity)

        self.data['equity'] = equity_curve
        return self.data

    def get_performance_metrics(self):
        """计算绩效指标"""
        returns = self.data['equity'].pct_change().dropna()

        metrics = {
            'Total Return': (self.data['equity'].iloc[-1] / self.initial_capital - 1) * 100,
            'Annual Return': self.calculate_annual_return(),
            'Sharpe Ratio': self.calculate_sharpe_ratio(returns),
            'Max Drawdown': self.calculate_max_drawdown(),
            'Win Rate': self.calculate_win_rate(),
            'Number of Trades': len(self.trades)
        }

        return metrics

    def calculate_sharpe_ratio(self, returns, risk_free_rate=0.02):
        """计算夏普比率"""
        excess_returns = returns - risk_free_rate/252
        if excess_returns.std() == 0:
            return 0
        return np.sqrt(252) * excess_returns.mean() / excess_returns.std()

    def calculate_max_drawdown(self):
        """计算最大回撤"""
        equity = self.data['equity']
        running_max = equity.expanding().max()
        drawdown = (equity - running_max) / running_max
        return drawdown.min() * 100

    def calculate_win_rate(self):
        """计算胜率"""
        if len(self.trades) < 2:
            return 0

        wins = 0
        for i in range(1, len(self.trades), 2):
            if i < len(self.trades):
                buy_price = self.trades[i-1]['price']
                sell_price = self.trades[i]['price']
                if sell_price > buy_price:
                    wins += 1

        return wins / (len(self.trades) / 2) * 100 if len(self.trades) > 0 else 0
```

---

## 5. 风险管理

### 5.1 仓位管理

```python
class PositionSizer:
    """
    仓位管理系统
    """
    def __init__(self, capital, risk_per_trade=0.02):
        self.capital = capital
        self.risk_per_trade = risk_per_trade

    def fixed_fractional(self, entry_price, stop_loss):
        """
        固定分数法
        """
        risk_amount = self.capital * self.risk_per_trade
        risk_per_share = entry_price - stop_loss
        shares = int(risk_amount / risk_per_share)
        return shares

    def kelly_criterion(self, win_rate, avg_win, avg_loss):
        """
        凯利公式
        """
        kelly = win_rate - (1 - win_rate) / (avg_win / avg_loss)
        # 使用半凯利更保守
        return max(0, kelly * 0.5)

    def volatility_based(self, current_volatility, target_volatility=0.15):
        """
        基于波动率的仓位
        """
        if current_volatility == 0:
            return 1.0
        position_size = min(1.0, target_volatility / current_volatility)
        return position_size
```

### 5.2 止损止盈

```python
class StopLossManager:
    """
    止损管理
    """
    def __init__(self, entry_price, stop_loss_pct=0.05, take_profit_pct=0.10):
        self.entry_price = entry_price
        self.stop_loss_pct = stop_loss_pct
        self.take_profit_pct = take_profit_pct
        self.stop_loss = entry_price * (1 - stop_loss_pct)
        self.take_profit = entry_price * (1 + take_profit_pct)
        self.highest_price = entry_price

    def update_trailing_stop(self, current_price, trailing_pct=0.05):
        """
        更新跟踪止损
        """
        if current_price > self.highest_price:
            self.highest_price = current_price
            self.stop_loss = current_price * (1 - trailing_pct)

    def should_exit(self, current_price):
        """
        判断是否应该退出
        """
        if current_price <= self.stop_loss:
            return True, 'Stop Loss'
        elif current_price >= self.take_profit:
            return True, 'Take Profit'
        return False, None
```

---

## 6. 实盘交易

### 6.1 使用Alpaca API

```python
import alpaca_trade_api as tradeapi

class AlpacaTrader:
    """
    Alpaca实盘交易接口
    """
    def __init__(self, api_key, secret_key, base_url='https://paper-api.alpaca.markets'):
        self.api = tradeapi.REST(api_key, secret_key, base_url, api_version='v2')

    def get_account(self):
        """获取账户信息"""
        account = self.api.get_account()
        return {
            'cash': float(account.cash),
            'portfolio_value': float(account.portfolio_value),
            'buying_power': float(account.buying_power)
        }

    def place_order(self, symbol, qty, side, order_type='market'):
        """下单"""
        try:
            order = self.api.submit_order(
                symbol=symbol,
                qty=qty,
                side=side,
                type=order_type,
                time_in_force='gtc'
            )
            return order
        except Exception as e:
            print(f"Order failed: {e}")
            return None

    def get_positions(self):
        """获取当前持仓"""
        positions = self.api.list_positions()
        return [{
            'symbol': p.symbol,
            'qty': float(p.qty),
            'market_value': float(p.market_value),
            'unrealized_pl': float(p.unrealized_pl)
        } for p in positions]

    def cancel_all_orders(self):
        """取消所有订单"""
        self.api.cancel_all_orders()
```

### 6.2 自动化交易系统

```python
import schedule
import time

class AutoTradingSystem:
    """
    自动化交易系统
    """
    def __init__(self, strategy, trader):
        self.strategy = strategy
        self.trader = trader

    def run_strategy(self):
        """执行策略"""
        # 获取最新数据
        data = self.get_latest_data()

        # 生成信号
        signals = self.strategy.generate_signals(data)

        # 执行交易
        for symbol, signal in signals.items():
            current_position = self.get_position(symbol)

            if signal == 1 and current_position == 0:
                # 买入
                qty = self.calculate_position_size(symbol)
                self.trader.place_order(symbol, qty, 'buy')

            elif signal == -1 and current_position > 0:
                # 卖出
                self.trader.place_order(symbol, current_position, 'sell')

    def start(self):
        """启动自动交易"""
        # 每分钟检查一次
        schedule.every(1).minutes.do(self.run_strategy)

        while True:
            schedule.run_pending()
            time.sleep(1)
```

---

## 7. 绩效评估

### 7.1 关键指标

```python
import numpy as np
import pandas as pd

class PerformanceAnalyzer:
    """
    绩效分析器
    """
    def __init__(self, returns, benchmark_returns=None):
        self.returns = returns
        self.benchmark_returns = benchmark_returns

    def total_return(self):
        """总收益率"""
        return (1 + self.returns).prod() - 1

    def annual_return(self):
        """年化收益率"""
        days = len(self.returns)
        total_return = self.total_return()
        years = days / 252
        return (1 + total_return) ** (1/years) - 1

    def sharpe_ratio(self, risk_free_rate=0.02):
        """夏普比率"""
        excess_returns = self.returns - risk_free_rate/252
        return np.sqrt(252) * excess_returns.mean() / excess_returns.std()

    def sortino_ratio(self, risk_free_rate=0.02):
        """索提诺比率"""
        excess_returns = self.returns - risk_free_rate/252
        downside_returns = excess_returns[excess_returns < 0]
        downside_std = np.sqrt(np.mean(downside_returns**2))
        return np.sqrt(252) * excess_returns.mean() / downside_std

    def max_drawdown(self):
        """最大回撤"""
        cumulative = (1 + self.returns).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        return drawdown.min()

    def calmar_ratio(self):
        """卡玛比率"""
        return self.annual_return() / abs(self.max_drawdown())

    def value_at_risk(self, confidence=0.95):
        """VaR风险价值"""
        return np.percentile(self.returns, (1-confidence)*100)

    def generate_report(self):
        """生成完整报告"""
        report = {
            'Total Return': f"{self.total_return()*100:.2f}%",
            'Annual Return': f"{self.annual_return()*100:.2f}%",
            'Sharpe Ratio': f"{self.sharpe_ratio():.2f}",
            'Sortino Ratio': f"{self.sortino_ratio():.2f}",
            'Max Drawdown': f"{self.max_drawdown()*100:.2f}%",
            'Calmar Ratio': f"{self.calmar_ratio():.2f}",
            'VaR (95%)': f"{self.value_at_risk()*100:.2f}%",
            'Volatility': f"{self.returns.std()*np.sqrt(252)*100:.2f}%"
        }

        if self.benchmark_returns is not None:
            benchmark_analyzer = PerformanceAnalyzer(self.benchmark_returns)
            report['Alpha'] = f"{(self.annual_return() - benchmark_analyzer.annual_return())*100:.2f}%"

        return report
```

### 7.2 可视化绩效

```python
import matplotlib.pyplot as plt
import seaborn as sns

def plot_performance(returns, benchmark_returns=None):
    """
    绘制绩效图表
    """
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))

    # 累计收益
    cumulative = (1 + returns).cumprod()
    axes[0, 0].plot(cumulative, label='Strategy')
    if benchmark_returns is not None:
        benchmark_cumulative = (1 + benchmark_returns).cumprod()
        axes[0, 0].plot(benchmark_cumulative, label='Benchmark', alpha=0.7)
    axes[0, 0].set_title('Cumulative Returns')
    axes[0, 0].legend()
    axes[0, 0].grid(True)

    # 回撤
    running_max = cumulative.expanding().max()
    drawdown = (cumulative - running_max) / running_max
    axes[0, 1].fill_between(drawdown.index, drawdown, 0, alpha=0.3, color='red')
    axes[0, 1].set_title('Drawdown')
    axes[0, 1].grid(True)

    # 收益分布
    axes[1, 0].hist(returns, bins=50, alpha=0.7)
    axes[1, 0].axvline(returns.mean(), color='r', linestyle='--', label='Mean')
    axes[1, 0].set_title('Returns Distribution')
    axes[1, 0].legend()
    axes[1, 0].grid(True)

    # 滚动夏普比率
    rolling_sharpe = returns.rolling(60).mean() / returns.rolling(60).std() * np.sqrt(252)
    axes[1, 1].plot(rolling_sharpe)
    axes[1, 1].axhline(0, color='r', linestyle='--', alpha=0.5)
    axes[1, 1].set_title('Rolling Sharpe Ratio (60 days)')
    axes[1, 1].grid(True)

    plt.tight_layout()
    plt.show()
```

---

## 🔧 开源量化框架

### Python框架
1. **Backtrader**
   - [GitHub](https://github.com/mdn/backtrader)
   - 功能全面的回测框架

2. **Zipline**
   - [GitHub](https://github.com/quantopian/zipline)
   - Quantopian开源

3. **VectorBT**
   - [GitHub](https://github.com/polakowo/vectorbt)
   - 向量化回测,速度快

4. **PyAlgoTrade**
   - [GitHub](https://github.com/gbeced/pyalgotrade)
   - 事件驱动回测

5. **QuantConnect LEAN**
   - [GitHub](https://github.com/QuantConnect/Lean)
   - 机构级开源引擎

---

## 📚 推荐资源

### 网站和博客
- **QuantStart**: [quantstart.com](https://www.quantstart.com/)
- **Quantocracy**: 量化博客聚合
- **Two Sigma**: [twosigma.com/insights](https://www.twosigma.com/insights/)

### 论坛社区
- **Quantitative Finance Stack Exchange**
- **r/algotrading** on Reddit
- **Elite Trader论坛**

### 学术期刊
- **Journal of Financial Economics**
- **Review of Financial Studies**
- **Quantitative Finance**

---

## ⚠️ 实盘交易注意事项

1. **先纸上交易**: 充分测试后再实盘
2. **小仓位开始**: 不要一次投入太多资金
3. **监控系统**: 设置报警和监控机制
4. **记录日志**: 详细记录每笔交易
5. **持续优化**: 根据实盘表现调整策略
6. **风险控制**: 永远是第一位

---

**下一步**: 学习 [机器学习应用](../07-machine-learning/README.md)
