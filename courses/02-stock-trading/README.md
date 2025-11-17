# 📈 美股交易完整教程

## 目录

1. [美股市场基础](#1-美股市场基础)
2. [交易机制与规则](#2-交易机制与规则)
3. [股票分类与板块](#3-股票分类与板块)
4. [财务报表分析](#4-财务报表分析)
5. [估值方法](#5-估值方法)
6. [美股交易策略](#6-美股交易策略)
7. [期权交易](#7-期权交易)

---

## 1. 美股市场基础

### 1.1 市场结构

#### 主要交易所
1. **纽约证券交易所 (NYSE)**
   - 全球最大的证券交易所
   - 市值超过25万亿美元
   - 蓝筹股为主

2. **纳斯达克 (NASDAQ)**
   - 科技股集中地
   - 全电子化交易
   - 创新型公司

3. **其他市场**
   - NYSE American (小型股)
   - OTC市场 (场外交易)

#### 市场指数
- **道琼斯工业平均指数 (DJIA)**: 30只蓝筹股
- **标准普尔500 (S&P 500)**: 500家大型公司
- **纳斯达克综合指数 (NASDAQ Composite)**: 科技股为主
- **罗素2000 (Russell 2000)**: 小盘股指数

### 1.2 市场参与者

1. **个人投资者 (Retail Investors)**
2. **机构投资者 (Institutional Investors)**
   - 对冲基金
   - 共同基金
   - 养老金
   - 保险公司

3. **做市商 (Market Makers)**
4. **算法交易者 (Algorithmic Traders)**

### 1.3 学习资源

#### 📚 经典书籍
- **《聪明的投资者》(The Intelligent Investor)**
  - 作者: Benjamin Graham
  - 价值投资圣经
  - [Amazon链接](https://www.amazon.com/Intelligent-Investor-Definitive-Value-Investing/dp/0060555661)

- **《漫步华尔街》(A Random Walk Down Wall Street)**
  - 作者: Burton Malkiel
  - 市场效率理论

- **《股票大作手回忆录》(Reminiscences of a Stock Operator)**
  - 作者: Edwin Lefèvre
  - 投机大师Jesse Livermore传记

#### 🎓 在线课程
- **Coursera - 金融市场 (Financial Markets)**
  - [链接](https://www.coursera.org/learn/financial-markets-global)
  - 耶鲁大学Robert Shiller教授
  - 诺贝尔经济学奖得主授课

- **Khan Academy - 股票与债券**
  - [链接](https://www.khanacademy.org/economics-finance-domain/core-finance/stock-and-bonds)
  - 完全免费

#### 🌐 资讯网站
- **Bloomberg**: [bloomberg.com](https://www.bloomberg.com/)
- **Yahoo Finance**: [finance.yahoo.com](https://finance.yahoo.com/)
- **Seeking Alpha**: [seekingalpha.com](https://seekingalpha.com/)
- **MarketWatch**: [marketwatch.com](https://www.marketwatch.com/)

---

## 2. 交易机制与规则

### 2.1 交易时间

#### 常规交易时段
- **Pre-Market**: 4:00 AM - 9:30 AM EST
- **Regular Trading**: 9:30 AM - 4:00 PM EST
- **After-Hours**: 4:00 PM - 8:00 PM EST

#### 市场休市日
- 新年
- 马丁·路德·金纪念日
- 总统日
- 耶稣受难日
- 阵亡将士纪念日
- 独立日
- 劳工节
- 感恩节
- 圣诞节

### 2.2 订单类型

#### 市价单 (Market Order)
立即以当前最佳价格成交

```python
# 示例代码
def place_market_order(symbol, quantity, side='buy'):
    """
    下市价单
    symbol: 股票代码
    quantity: 数量
    side: 'buy' 或 'sell'
    """
    order = {
        'symbol': symbol,
        'qty': quantity,
        'side': side,
        'type': 'market',
        'time_in_force': 'day'
    }
    return order
```

#### 限价单 (Limit Order)
指定价格或更好的价格成交

```python
def place_limit_order(symbol, quantity, limit_price, side='buy'):
    """
    下限价单
    """
    order = {
        'symbol': symbol,
        'qty': quantity,
        'side': side,
        'type': 'limit',
        'limit_price': limit_price,
        'time_in_force': 'gtc'  # Good Till Cancelled
    }
    return order
```

#### 止损单 (Stop Order)
价格触发后转为市价单

#### 止损限价单 (Stop-Limit Order)
价格触发后转为限价单

### 2.3 交易规则

#### Pattern Day Trader (PDT) 规则
- 账户少于$25,000
- 5个交易日内进行4次或以上日内交易
- 将被标记为PDT

#### T+2结算
股票交易后2个交易日结算

#### Short Sale Restriction (SSR)
股票下跌10%触发限制做空规则

#### 涨跌幅熔断
- Level 1: 下跌7% - 暂停15分钟
- Level 2: 下跌13% - 暂停15分钟
- Level 3: 下跌20% - 停止交易

### 2.4 券商选择

#### 主流券商
1. **Interactive Brokers (IB)**
   - 专业交易者首选
   - 低佣金
   - API支持好
   - [interactivebrokers.com](https://www.interactivebrokers.com/)

2. **TD Ameritrade**
   - 教育资源丰富
   - thinkorswim平台
   - [tdameritrade.com](https://www.tdameritrade.com/)

3. **Charles Schwab**
   - 全面服务
   - 研究工具强大

4. **Robinhood**
   - 零佣金
   - 界面友好
   - 适合新手

5. **Alpaca** (适合量化交易)
   - API优先
   - 零佣金
   - [alpaca.markets](https://alpaca.markets/)

---

## 3. 股票分类与板块

### 3.1 按市值分类

#### 大盘股 (Large Cap)
- 市值 > $10B
- 例: AAPL, MSFT, GOOGL
- 稳定性高

#### 中盘股 (Mid Cap)
- 市值 $2B - $10B
- 成长潜力与风险并存

#### 小盘股 (Small Cap)
- 市值 < $2B
- 高成长高风险

### 3.2 按行业分类 (GICS)

#### 11个主要板块
1. **信息技术 (IT)**: AAPL, MSFT, NVDA
2. **医疗保健 (Healthcare)**: JNJ, UNH, PFE
3. **金融 (Financials)**: JPM, BAC, GS
4. **非必需消费品 (Consumer Discretionary)**: AMZN, TSLA, HD
5. **通讯服务 (Communication Services)**: GOOGL, META, NFLX
6. **工业 (Industrials)**: BA, CAT, UPS
7. **必需消费品 (Consumer Staples)**: PG, KO, WMT
8. **能源 (Energy)**: XOM, CVX, COP
9. **公用事业 (Utilities)**: NEE, DUK, SO
10. **房地产 (Real Estate)**: AMT, PLD, SPG
11. **材料 (Materials)**: LIN, APD, SHW

### 3.3 热门主题投资

#### 科技股 (FAANG+)
- Facebook (Meta)
- Apple
- Amazon
- Netflix
- Google (Alphabet)
- Microsoft
- Tesla

#### 半导体
- NVDA (英伟达)
- AMD (超微)
- INTC (英特尔)
- TSM (台积电)

#### 清洁能源
- TSLA (特斯拉)
- ENPH (Enphase)
- SEDG (SolarEdge)

#### 生物科技
- MRNA (Moderna)
- BNTX (BioNTech)
- REGN (Regeneron)

### 3.4 ETF投资

#### 指数ETF
- **SPY**: S&P 500 ETF
- **QQQ**: 纳斯达克100 ETF
- **DIA**: 道琼斯ETF
- **IWM**: 罗素2000 ETF

#### 板块ETF
- **XLK**: 科技板块
- **XLF**: 金融板块
- **XLE**: 能源板块
- **XLV**: 医疗板块

#### 主题ETF
- **ARK**: Cathie Wood的创新基金
- **ARKK**: 创新科技
- **ARKG**: 基因组革命

---

## 4. 财务报表分析

### 4.1 三大报表

#### 资产负债表 (Balance Sheet)
反映公司特定时点的财务状况

**核心公式:**
```
资产 = 负债 + 股东权益
Assets = Liabilities + Shareholders' Equity
```

**关键指标:**
```python
# 流动比率
current_ratio = current_assets / current_liabilities

# 速动比率
quick_ratio = (current_assets - inventory) / current_liabilities

# 资产负债率
debt_to_assets = total_liabilities / total_assets

# 股东权益比率
equity_ratio = shareholders_equity / total_assets
```

#### 利润表 (Income Statement)
反映公司一段时间的经营成果

**结构:**
```
营业收入 (Revenue)
- 营业成本 (COGS)
= 毛利润 (Gross Profit)
- 运营费用 (Operating Expenses)
= 营业利润 (Operating Income/EBIT)
- 利息和税 (Interest & Tax)
= 净利润 (Net Income)
```

**关键指标:**
```python
# 毛利率
gross_margin = (revenue - cogs) / revenue

# 营业利润率
operating_margin = operating_income / revenue

# 净利率
net_margin = net_income / revenue

# 每股收益
eps = net_income / shares_outstanding
```

#### 现金流量表 (Cash Flow Statement)
反映现金流入流出

**三大类:**
1. **经营活动现金流 (Operating CF)**
2. **投资活动现金流 (Investing CF)**
3. **融资活动现金流 (Financing CF)**

```python
# 自由现金流
free_cash_flow = operating_cash_flow - capital_expenditures

# 现金流利润质量
cash_flow_quality = operating_cash_flow / net_income
```

### 4.2 财务比率分析

#### 盈利能力
```python
# ROE (股东权益回报率)
roe = net_income / shareholders_equity

# ROA (资产回报率)
roa = net_income / total_assets

# ROIC (投入资本回报率)
roic = nopat / invested_capital
```

#### 估值比率
```python
# P/E (市盈率)
pe_ratio = stock_price / eps

# P/B (市净率)
pb_ratio = stock_price / book_value_per_share

# P/S (市销率)
ps_ratio = market_cap / revenue

# EV/EBITDA
ev_ebitda = enterprise_value / ebitda
```

#### 成长性
```python
# 收入增长率
revenue_growth = (revenue_current - revenue_prior) / revenue_prior

# EPS增长率
eps_growth = (eps_current - eps_prior) / eps_prior

# PEG比率
peg_ratio = pe_ratio / eps_growth_rate
```

### 4.3 数据获取

#### Python实现
```python
import yfinance as yf
import pandas as pd

def get_financial_data(ticker):
    """
    获取股票财务数据
    """
    stock = yf.Ticker(ticker)

    # 基本信息
    info = stock.info

    # 财务报表
    income_stmt = stock.income_stmt
    balance_sheet = stock.balance_sheet
    cash_flow = stock.cashflow

    # 计算关键指标
    metrics = {
        'Market Cap': info.get('marketCap'),
        'P/E Ratio': info.get('trailingPE'),
        'Forward P/E': info.get('forwardPE'),
        'PEG Ratio': info.get('pegRatio'),
        'P/B Ratio': info.get('priceToBook'),
        'ROE': info.get('returnOnEquity'),
        'ROA': info.get('returnOnAssets'),
        'Profit Margin': info.get('profitMargins'),
        'Debt to Equity': info.get('debtToEquity')
    }

    return metrics

# 使用示例
aapl_metrics = get_financial_data('AAPL')
print(aapl_metrics)
```

### 4.4 学习资源

#### 📚 推荐书籍
- **《财务报表分析与证券估值》**
  - 作者: Stephen Penman
  - CFA必读

- **《巴菲特教你读财报》**
  - 作者: Mary Buffett
  - 实用易懂

#### 🎓 在线课程
- **Coursera - 财务会计基础**
  - [链接](https://www.coursera.org/learn/wharton-accounting)
  - 沃顿商学院

#### 🔧 分析工具
- **Finviz**: [finviz.com](https://finviz.com/) - 股票筛选器
- **GuruFocus**: [gurufocus.com](https://www.gurufocus.com/) - 价值投资
- **Morningstar**: [morningstar.com](https://www.morningstar.com/) - 专业分析

---

## 5. 估值方法

### 5.1 相对估值法

#### 市盈率法 (P/E Valuation)
```python
def pe_valuation(eps, industry_avg_pe):
    """
    市盈率估值
    """
    fair_value = eps * industry_avg_pe
    return fair_value

# 示例
eps = 6.50  # Apple EPS
industry_pe = 25
estimated_price = pe_valuation(eps, industry_pe)
print(f"估值: ${estimated_price}")
```

#### PEG估值
```python
def peg_valuation(eps, growth_rate, target_peg=1.0):
    """
    PEG估值法
    growth_rate: 百分比 (如20表示20%)
    """
    fair_pe = growth_rate * target_peg
    fair_value = eps * fair_pe
    return fair_value
```

### 5.2 绝对估值法

#### 股利折现模型 (DDM)
```python
def gordon_growth_model(dividend, growth_rate, required_return):
    """
    戈登增长模型
    dividend: 下一年预期股利
    growth_rate: 永续增长率
    required_return: 要求回报率
    """
    if required_return <= growth_rate:
        return None  # 模型不适用

    fair_value = dividend / (required_return - growth_rate)
    return fair_value

# 示例
d1 = 0.92  # 下年预期股利
g = 0.05   # 5%增长率
r = 0.10   # 10%要求回报
value = gordon_growth_model(d1, g, r)
```

#### 自由现金流折现 (DCF)
```python
import numpy as np

def dcf_valuation(fcf_projections, terminal_growth, wacc, shares_outstanding):
    """
    DCF估值
    fcf_projections: 未来5-10年自由现金流预测列表
    terminal_growth: 永续增长率
    wacc: 加权平均资本成本
    shares_outstanding: 流通股数
    """
    # 预测期现值
    pv_fcf = sum([fcf / (1 + wacc)**i for i, fcf in enumerate(fcf_projections, 1)])

    # 终值
    terminal_fcf = fcf_projections[-1] * (1 + terminal_growth)
    terminal_value = terminal_fcf / (wacc - terminal_growth)
    pv_terminal = terminal_value / (1 + wacc)**len(fcf_projections)

    # 企业价值
    enterprise_value = pv_fcf + pv_terminal

    # 每股价值 (简化版,未考虑债务和现金)
    value_per_share = enterprise_value / shares_outstanding

    return value_per_share

# 示例
fcf = [10e9, 11e9, 12e9, 13e9, 14e9]  # 未来5年FCF (单位:十亿)
tv_growth = 0.03  # 3%永续增长
wacc = 0.09       # 9% WACC
shares = 16e9     # 160亿股

fair_value = dcf_valuation(fcf, tv_growth, wacc, shares)
print(f"DCF估值: ${fair_value:.2f}")
```

### 5.3 WACC计算

```python
def calculate_wacc(market_value_equity, market_value_debt,
                   cost_of_equity, cost_of_debt, tax_rate):
    """
    计算加权平均资本成本
    """
    total_value = market_value_equity + market_value_debt
    weight_equity = market_value_equity / total_value
    weight_debt = market_value_debt / total_value

    wacc = (weight_equity * cost_of_equity +
            weight_debt * cost_of_debt * (1 - tax_rate))

    return wacc
```

### 5.4 学习资源

#### 📚 估值书籍
- **《估值》(Valuation)**
  - 作者: McKinsey & Company
  - 估值圣经

- **《证券分析》(Security Analysis)**
  - 作者: Benjamin Graham
  - 价值投资经典

#### 🎓 在线课程
- **NYU Stern - 估值课程**
  - Aswath Damodaran教授
  - [YouTube播放列表](https://www.youtube.com/user/ASWATHdam)
  - 免费且权威

---

## 6. 美股交易策略

### 6.1 动量策略

#### 相对强度策略
```python
import pandas as pd
import numpy as np

def relative_strength_strategy(prices_df, lookback=60, top_n=10):
    """
    相对强度策略:选择表现最好的股票
    prices_df: DataFrame,列为不同股票,索引为日期
    lookback: 回看周期
    top_n: 选择前N只股票
    """
    # 计算收益率
    returns = prices_df.pct_change(lookback)

    # 每月重新排名
    monthly_rankings = returns.resample('M').last()

    # 选择表现最好的股票
    selected = monthly_rankings.apply(lambda x: x.nlargest(top_n).index.tolist(), axis=1)

    return selected
```

#### 52周新高策略
```python
def week_52_high_strategy(df, window=252):
    """
    买入创52周新高的股票
    """
    df['52w_high'] = df['Close'].rolling(window).max()
    df['signal'] = (df['Close'] >= df['52w_high'] * 0.98).astype(int)
    return df
```

### 6.2 均值回归策略

#### 布林带策略
```python
def bollinger_bands_strategy(df, window=20, num_std=2):
    """
    布林带均值回归策略
    """
    df['SMA'] = df['Close'].rolling(window).mean()
    df['STD'] = df['Close'].rolling(window).std()
    df['Upper'] = df['SMA'] + (df['STD'] * num_std)
    df['Lower'] = df['SMA'] - (df['STD'] * num_std)

    # 信号
    df['signal'] = 0
    df.loc[df['Close'] < df['Lower'], 'signal'] = 1   # 买入
    df.loc[df['Close'] > df['Upper'], 'signal'] = -1  # 卖出

    return df
```

### 6.3 配对交易

#### 协整配对策略
```python
from statsmodels.tsa.stattools import cointeg test

def find_cointegrated_pairs(dataframe, threshold=0.05):
    """
    寻找协整股票对
    """
    n = dataframe.shape[1]
    pairs = []

    for i in range(n):
        for j in range(i+1, n):
            stock1 = dataframe.columns[i]
            stock2 = dataframe.columns[j]

            result = coint(dataframe[stock1], dataframe[stock2])
            pvalue = result[1]

            if pvalue < threshold:
                pairs.append((stock1, stock2, pvalue))

    return sorted(pairs, key=lambda x: x[2])

def pairs_trading_signals(price1, price2):
    """
    生成配对交易信号
    """
    # 计算价差
    spread = price1 - price2

    # Z-score标准化
    z_score = (spread - spread.mean()) / spread.std()

    # 信号
    signals = pd.DataFrame(index=price1.index)
    signals['z_score'] = z_score
    signals['long_entry'] = z_score < -2   # 做多价差
    signals['short_entry'] = z_score > 2   # 做空价差
    signals['exit'] = abs(z_score) < 0.5   # 平仓

    return signals
```

### 6.4 事件驱动策略

#### 财报公告策略
```python
def earnings_announcement_strategy(ticker, days_before=5, days_after=5):
    """
    财报前后的交易策略
    """
    import yfinance as yf

    stock = yf.Ticker(ticker)
    earnings_dates = stock.earnings_dates

    # 分析财报前后的价格变动
    # 实现略...
    pass
```

#### 并购套利
监控并购公告,买入目标公司股票

### 6.5 量化选股

#### 多因子选股模型
```python
def multi_factor_stock_selection(universe, factors, weights):
    """
    多因子选股模型
    universe: 股票池DataFrame
    factors: 因子列表 ['pe', 'pb', 'roe', 'momentum']
    weights: 因子权重
    """
    # 标准化因子
    for factor in factors:
        universe[f'{factor}_score'] = (
            (universe[factor] - universe[factor].mean()) /
            universe[factor].std()
        )

    # 计算综合得分
    universe['total_score'] = sum(
        universe[f'{factor}_score'] * weight
        for factor, weight in zip(factors, weights)
    )

    # 排名选股
    universe['rank'] = universe['total_score'].rank(ascending=False)

    return universe.sort_values('rank')
```

### 6.6 学习资源

#### 📚 策略书籍
- **《量化交易》** by Ernest Chan
  - 实用量化策略

- **《算法交易》** by Robert Kissell
  - 机构级策略

#### 💻 回测平台
- **Quantopian** (已关闭但资料仍有价值)
  - [GitHub资料](https://github.com/quantopian)

- **QuantConnect**
  - [quantconnect.com](https://www.quantconnect.com/)
  - 云端回测平台

- **Backtrader**
  - [backtrader.com](https://www.backtrader.com/)
  - Python回测框架

---

## 7. 期权交易

### 7.1 期权基础

#### 期权类型
1. **看涨期权 (Call Option)**
   - 买入权利:未来以执行价买入
   - 适用:看涨时买入call

2. **看跌期权 (Put Option)**
   - 卖出权利:未来以执行价卖出
   - 适用:看跌时买入put

#### 关键术语
- **Strike Price (行权价)**: 执行期权的价格
- **Premium (权利金)**: 购买期权的成本
- **Expiration Date (到期日)**: 期权失效日期
- **In/At/Out of the Money**: 实值/平值/虚值

### 7.2 期权定价

#### Black-Scholes模型
```python
import numpy as np
from scipy.stats import norm

def black_scholes_call(S, K, T, r, sigma):
    """
    Black-Scholes看涨期权定价
    S: 标的价格
    K: 行权价
    T: 到期时间(年)
    r: 无风险利率
    sigma: 波动率
    """
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)

    call_price = S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)
    return call_price

def black_scholes_put(S, K, T, r, sigma):
    """
    Black-Scholes看跌期权定价
    """
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)

    put_price = K*np.exp(-r*T)*norm.cdf(-d2) - S*norm.cdf(-d1)
    return put_price

# 示例
call_value = black_scholes_call(S=100, K=105, T=0.25, r=0.05, sigma=0.20)
print(f"Call期权价格: ${call_value:.2f}")
```

#### Greeks希腊字母
```python
def calculate_greeks(S, K, T, r, sigma, option_type='call'):
    """
    计算期权Greeks
    """
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)

    # Delta: 价格敏感度
    if option_type == 'call':
        delta = norm.cdf(d1)
    else:
        delta = norm.cdf(d1) - 1

    # Gamma: Delta变化率
    gamma = norm.pdf(d1) / (S * sigma * np.sqrt(T))

    # Vega: 波动率敏感度
    vega = S * norm.pdf(d1) * np.sqrt(T) / 100

    # Theta: 时间衰减
    if option_type == 'call':
        theta = (-S*norm.pdf(d1)*sigma/(2*np.sqrt(T))
                 - r*K*np.exp(-r*T)*norm.cdf(d2)) / 365
    else:
        theta = (-S*norm.pdf(d1)*sigma/(2*np.sqrt(T))
                 + r*K*np.exp(-r*T)*norm.cdf(-d2)) / 365

    # Rho: 利率敏感度
    if option_type == 'call':
        rho = K*T*np.exp(-r*T)*norm.cdf(d2) / 100
    else:
        rho = -K*T*np.exp(-r*T)*norm.cdf(-d2) / 100

    return {
        'Delta': delta,
        'Gamma': gamma,
        'Vega': vega,
        'Theta': theta,
        'Rho': rho
    }
```

### 7.3 期权策略

#### Covered Call (备兑开仓)
```python
def covered_call_strategy(stock_price, strike, premium, shares=100):
    """
    持有股票 + 卖出call
    """
    # 收益场景分析
    stock_prices = np.arange(stock_price*0.8, stock_price*1.2, 1)
    profits = []

    for S in stock_prices:
        # 股票损益
        stock_pnl = (S - stock_price) * shares

        # 期权损益
        option_pnl = premium * shares
        if S > strike:
            option_pnl -= (S - strike) * shares

        total_pnl = stock_pnl + option_pnl
        profits.append(total_pnl)

    return stock_prices, profits
```

#### Protective Put (保护性看跌)
买入股票 + 买入put,类似买保险

#### Iron Condor (铁鹰式)
卖出OTM call + 买入更OTM call + 卖出OTM put + 买入更OTM put

#### Straddle (跨式)
同时买入相同行权价的call和put,适合波动率交易

### 7.4 隐含波动率

#### IV计算
```python
from scipy.optimize import minimize_scalar

def implied_volatility(market_price, S, K, T, r, option_type='call'):
    """
    计算隐含波动率
    """
    def objective(sigma):
        if option_type == 'call':
            model_price = black_scholes_call(S, K, T, r, sigma)
        else:
            model_price = black_scholes_put(S, K, T, r, sigma)
        return abs(model_price - market_price)

    result = minimize_scalar(objective, bounds=(0.01, 5), method='bounded')
    return result.x

# 示例
iv = implied_volatility(market_price=5.50, S=100, K=105,
                        T=0.25, r=0.05, option_type='call')
print(f"隐含波动率: {iv*100:.2f}%")
```

### 7.5 学习资源

#### 📚 期权书籍
- **《期权、期货及其他衍生产品》**
  - 作者: John Hull
  - 衍生品圣经

- **《期权波动率与定价》**
  - 作者: Sheldon Natenberg
  - 期权交易员必读

#### 🎓 在线课程
- **Coursera - 期权与期货市场**
  - 多个大学提供

#### 🔧 工具平台
- **OptionStrat**: [optionstrat.com](https://optionstrat.com/) - 策略可视化
- **OptionsPlay**: 期权分析
- **CBOE**: [cboe.com](https://www.cboe.com/) - 期权数据

---

## 📖 综合学习路径

### 初级 (1-3个月)
1. 学习市场基础知识
2. 了解交易规则和机制
3. 学习读财报
4. 小额模拟交易

### 中级 (3-6个月)
1. 深入财务分析
2. 学习估值方法
3. 研究交易策略
4. 开始实盘交易

### 高级 (6-12个月)
1. 量化策略开发
2. 期权高级策略
3. 风险管理优化
4. 建立自己的交易系统

---

## 💡 实用工具清单

### 数据源
- **yfinance**: 免费历史数据
- **Alpha Vantage**: API数据
- **Polygon.io**: 专业数据
- **Quandl**: 另类数据

### 分析工具
- **TradingView**: 图表分析
- **Finviz**: 股票筛选
- **TipRanks**: 分析师评级
- **Koyfin**: 专业分析平台

### 开发框架
- **pandas**: 数据处理
- **numpy**: 数值计算
- **matplotlib/plotly**: 可视化
- **backtrader**: 回测框架

---

## ⚠️ 风险提示

- 股市有风险,投资需谨慎
- 不要使用杠杆超过你的承受能力
- 做好仓位管理和止损
- 持续学习,避免情绪交易

---

**下一步**: 学习 [技术分析](../03-technical-analysis/README.md) 或 [基本面分析](../04-fundamental-analysis/README.md)
