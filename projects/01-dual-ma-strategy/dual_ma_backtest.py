"""
双均线交易策略 - 完整回测示例
适用于: 美股和加密货币

策略逻辑:
- 快速均线上穿慢速均线 -> 买入信号
- 快速均线下穿慢速均线 -> 卖出信号

作者: Quant Trading System
日期: 2024
"""

import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
from datetime import datetime, timedelta


class DualMAStrategy:
    """
    双均线交易策略类
    """

    def __init__(self, symbol, start_date, end_date, fast_period=20, slow_period=50,
                 initial_capital=100000, commission=0.001):
        """
        初始化策略参数

        参数:
        - symbol: 股票代码 (如 'AAPL', 'BTC-USD')
        - start_date: 回测开始日期
        - end_date: 回测结束日期
        - fast_period: 快速均线周期
        - slow_period: 慢速均线周期
        - initial_capital: 初始资金
        - commission: 手续费率
        """
        self.symbol = symbol
        self.start_date = start_date
        self.end_date = end_date
        self.fast_period = fast_period
        self.slow_period = slow_period
        self.initial_capital = initial_capital
        self.commission = commission

        self.data = None
        self.trades = []

    def fetch_data(self):
        """获取历史数据"""
        print(f"获取 {self.symbol} 的历史数据...")
        try:
            self.data = yf.download(self.symbol, start=self.start_date,
                                   end=self.end_date, progress=False)
            self.data.columns = self.data.columns.str.lower()
            print(f"成功获取 {len(self.data)} 条数据")
            return True
        except Exception as e:
            print(f"数据获取失败: {e}")
            return False

    def calculate_indicators(self):
        """计算技术指标"""
        print("计算技术指标...")

        # 计算快速和慢速移动平均线
        self.data['ma_fast'] = self.data['close'].rolling(window=self.fast_period).mean()
        self.data['ma_slow'] = self.data['close'].rolling(window=self.slow_period).mean()

        # 生成交易信号
        self.data['signal'] = 0
        self.data.loc[self.data['ma_fast'] > self.data['ma_slow'], 'signal'] = 1
        self.data.loc[self.data['ma_fast'] < self.data['ma_slow'], 'signal'] = -1

        # 识别交易点 (信号变化)
        self.data['position'] = self.data['signal'].diff()

        # 删除NaN值
        self.data = self.data.dropna()

    def backtest(self):
        """执行回测"""
        print("执行回测...")

        cash = self.initial_capital
        holdings = 0
        equity_curve = []

        for i, (date, row) in enumerate(self.data.iterrows()):
            current_price = row['close']
            signal = row['signal']
            position_change = row['position']

            # 买入信号
            if position_change == 2:  # 从-1变为1
                shares = int(cash / current_price)
                cost = shares * current_price * (1 + self.commission)

                if cost <= cash:
                    cash -= cost
                    holdings = shares
                    self.trades.append({
                        'date': date,
                        'type': 'BUY',
                        'price': current_price,
                        'shares': shares,
                        'cash': cash,
                        'portfolio_value': cash + holdings * current_price
                    })
                    print(f"{date.strftime('%Y-%m-%d')}: 买入 {shares} 股 @ ${current_price:.2f}")

            # 卖出信号
            elif position_change == -2 and holdings > 0:  # 从1变为-1
                proceeds = holdings * current_price * (1 - self.commission)
                cash += proceeds

                self.trades.append({
                    'date': date,
                    'type': 'SELL',
                    'price': current_price,
                    'shares': holdings,
                    'cash': cash,
                    'portfolio_value': cash
                })
                print(f"{date.strftime('%Y-%m-%d')}: 卖出 {holdings} 股 @ ${current_price:.2f}")
                holdings = 0

            # 记录权益曲线
            equity = cash + holdings * current_price
            equity_curve.append(equity)

        self.data['equity'] = equity_curve
        self.data['returns'] = self.data['equity'].pct_change()

        # 如果最后还持有股票,以最后价格计算
        if holdings > 0:
            final_price = self.data.iloc[-1]['close']
            final_equity = cash + holdings * final_price
            print(f"\n回测结束时持有 {holdings} 股")
        else:
            final_equity = cash

        return final_equity

    def calculate_metrics(self):
        """计算绩效指标"""
        print("\n" + "="*60)
        print("绩效分析")
        print("="*60)

        final_value = self.data['equity'].iloc[-1]
        total_return = (final_value / self.initial_capital - 1) * 100

        # 计算年化收益
        days = (self.data.index[-1] - self.data.index[0]).days
        years = days / 365.25
        annual_return = ((final_value / self.initial_capital) ** (1/years) - 1) * 100

        # 计算最大回撤
        running_max = self.data['equity'].expanding().max()
        drawdown = (self.data['equity'] - running_max) / running_max
        max_drawdown = drawdown.min() * 100

        # 计算夏普比率
        returns = self.data['returns'].dropna()
        sharpe_ratio = np.sqrt(252) * returns.mean() / returns.std() if returns.std() > 0 else 0

        # 计算胜率
        win_trades = 0
        total_trades = 0

        for i in range(1, len(self.trades)):
            if self.trades[i]['type'] == 'SELL':
                buy_price = self.trades[i-1]['price']
                sell_price = self.trades[i]['price']
                if sell_price > buy_price:
                    win_trades += 1
                total_trades += 1

        win_rate = (win_trades / total_trades * 100) if total_trades > 0 else 0

        # 打印结果
        metrics = {
            '初始资金': f'${self.initial_capital:,.2f}',
            '最终资金': f'${final_value:,.2f}',
            '总收益率': f'{total_return:.2f}%',
            '年化收益率': f'{annual_return:.2f}%',
            '最大回撤': f'{max_drawdown:.2f}%',
            '夏普比率': f'{sharpe_ratio:.2f}',
            '交易次数': f'{len(self.trades)}',
            '胜率': f'{win_rate:.2f}%',
            '回测天数': f'{days}天'
        }

        for key, value in metrics.items():
            print(f"{key:12s}: {value}")

        print("="*60 + "\n")

        return metrics

    def plot_results(self):
        """可视化回测结果"""
        fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(15, 12), sharex=True)

        # 图1: 价格和均线
        ax1.plot(self.data.index, self.data['close'], label='价格', alpha=0.7, linewidth=1.5)
        ax1.plot(self.data.index, self.data['ma_fast'],
                label=f'MA{self.fast_period}', alpha=0.8, linewidth=1.2)
        ax1.plot(self.data.index, self.data['ma_slow'],
                label=f'MA{self.slow_period}', alpha=0.8, linewidth=1.2)

        # 标记买卖点
        buy_signals = self.data[self.data['position'] == 2]
        sell_signals = self.data[self.data['position'] == -2]

        ax1.scatter(buy_signals.index, buy_signals['close'],
                   marker='^', color='green', s=100, label='买入', zorder=5)
        ax1.scatter(sell_signals.index, sell_signals['close'],
                   marker='v', color='red', s=100, label='卖出', zorder=5)

        ax1.set_ylabel('价格 ($)', fontsize=12)
        ax1.set_title(f'{self.symbol} 双均线策略回测', fontsize=14, fontweight='bold')
        ax1.legend(loc='best')
        ax1.grid(True, alpha=0.3)

        # 图2: 权益曲线
        ax2.plot(self.data.index, self.data['equity'],
                label='策略权益', color='blue', linewidth=2)
        ax2.axhline(y=self.initial_capital, color='red',
                   linestyle='--', label='初始资金', alpha=0.5)
        ax2.fill_between(self.data.index, self.initial_capital, self.data['equity'],
                        where=(self.data['equity'] >= self.initial_capital),
                        alpha=0.3, color='green', label='盈利')
        ax2.fill_between(self.data.index, self.initial_capital, self.data['equity'],
                        where=(self.data['equity'] < self.initial_capital),
                        alpha=0.3, color='red', label='亏损')
        ax2.set_ylabel('权益 ($)', fontsize=12)
        ax2.legend(loc='best')
        ax2.grid(True, alpha=0.3)

        # 图3: 回撤
        running_max = self.data['equity'].expanding().max()
        drawdown = (self.data['equity'] - running_max) / running_max * 100

        ax3.fill_between(self.data.index, 0, drawdown,
                        alpha=0.5, color='red', label='回撤')
        ax3.set_ylabel('回撤 (%)', fontsize=12)
        ax3.set_xlabel('日期', fontsize=12)
        ax3.legend(loc='best')
        ax3.grid(True, alpha=0.3)

        plt.tight_layout()

        # 保存图片
        filename = f'{self.symbol}_backtest_result.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"图表已保存为: {filename}")

        plt.show()

    def run(self):
        """运行完整的回测流程"""
        print("\n" + "="*60)
        print(f"双均线策略回测 - {self.symbol}")
        print("="*60)
        print(f"回测周期: {self.start_date} 至 {self.end_date}")
        print(f"快速均线: MA{self.fast_period}")
        print(f"慢速均线: MA{self.slow_period}")
        print(f"初始资金: ${self.initial_capital:,.2f}")
        print(f"手续费率: {self.commission*100:.2f}%")
        print("="*60 + "\n")

        # 1. 获取数据
        if not self.fetch_data():
            return

        # 2. 计算指标
        self.calculate_indicators()

        # 3. 执行回测
        final_value = self.backtest()

        # 4. 计算绩效
        metrics = self.calculate_metrics()

        # 5. 可视化
        self.plot_results()

        return metrics


def main():
    """
    主函数 - 运行回测示例
    """
    # 设置回测参数
    symbol = 'AAPL'  # 可以改为 'BTC-USD', 'ETH-USD', 'TSLA' 等
    end_date = datetime.now()
    start_date = end_date - timedelta(days=730)  # 2年数据

    # 创建策略实例
    strategy = DualMAStrategy(
        symbol=symbol,
        start_date=start_date,
        end_date=end_date,
        fast_period=20,
        slow_period=50,
        initial_capital=100000,
        commission=0.001
    )

    # 运行回测
    strategy.run()

    print("\n回测完成!")
    print("\n提示:")
    print("- 可以修改 symbol 参数测试不同的股票或加密货币")
    print("- 可以调整 fast_period 和 slow_period 优化策略")
    print("- 可以修改 start_date 和 end_date 改变回测周期")


if __name__ == "__main__":
    main()
