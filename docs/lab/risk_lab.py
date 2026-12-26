#!/usr/bin/env python3
"""Hull 第 6 版练习 12.5 / 13.8。离线运行 python3 risk_lab.py，金额单位为美元。

配套数据 © John C. Hull，按 CC BY-NC 4.0 许可提取。来源、改动和口径见 README.md。
"""

import argparse
import csv
import math
from datetime import date
from pathlib import Path
from statistics import NormalDist, mean, pvariance

DATA = Path(__file__).with_name("indices_usd.csv")
COLUMNS = ["date", "sp500_usd", "ftse100_usd", "cac40_usd", "nikkei225_usd"]
NAMES = ("S&P 500", "FTSE 100", "CAC 40", "Nikkei 225")
BASE = (4_000_000, 3_000_000, 1_000_000, 2_000_000)  # §12.1、§13.3
EQUAL = (2_500_000,) * 4                            # 12.5、13.8
DECAY = 0.94
TAIL = 0.01


def load_data():
    """相邻两条共同交易日记录构成一个场景。原数据已折为美元。"""
    with DATA.open(encoding="utf-8-sig", newline="") as inp:
        rows = csv.reader(inp)
        if next(rows, None) != COLUMNS:
            raise ValueError("请使用配套 CSV，并保持指数列的原有顺序。")
        dates, levels = [], []
        for row in rows:
            if len(row) != 5:
                raise ValueError(f"CSV 第 {rows.line_num} 行缺列或多列。")
            day = date.fromisoformat(row[0])
            prices = tuple(map(float, row[1:]))
            if dates and day <= dates[-1]:
                raise ValueError(f"{day} 日期重复或顺序有误。")
            if not all(math.isfinite(x) and x > 0 for x in prices):
                raise ValueError(f"{day} 指数必须为有限正数。")
            dates.append(day)
            levels.append(prices)
    if len(dates) != 501 or dates[0] != date(2018, 5, 9) or dates[-1] != date(2020, 7, 8):
        raise ValueError("本例要求 2018-05-09 至 2020-07-08 共 501 条记录。")
    returns = [tuple(y / x - 1 for x, y in zip(prev, cur))
               for prev, cur in zip(levels, levels[1:])]
    return dates, returns


def losses_for(returns, holdings):
    """固定估值日的美元敞口，逐日重放同一组联合冲击。正数表示亏损。"""
    return [-sum(w * r for w, r in zip(holdings, row)) for row in returns]


def historical(losses):
    """仅复现 §12.1 的 500 个场景、一日 99% 离散样本约定。"""
    worst = sorted(losses, reverse=True)
    return worst[4], mean(worst[:4])


def gaussian(variance):
    """正态预测的均值设为零，保留完整精度到最后。"""
    normal = NormalDist()
    z = normal.inv_cdf(1 - TAIL)
    sigma = math.sqrt(variance)
    return z * sigma, normal.pdf(z) * sigma / TAIL


def ewma(losses, decay):
    # 持仓固定时，直接更新组合方差与先更新协方差矩阵再算 wᵀΣw 等价。
    # 初值用全窗总体方差，仅用于复现最后一天的结果，不能据此做样本外回测。
    variance = pvariance(losses)
    for loss in losses:  # 从最早到最近，最后一次更新纳入 2020-07-08 的收益
        variance = decay * variance + (1 - decay) * loss ** 2
    return variance


def report(losses):
    return (historical(losses), gaussian(pvariance(losses)), gaussian(ewma(losses, DECAY)))


def explain_shift(returns, variance):
    """对称分摊调仓前后正态 VaR 的差额，包含交叉项。只适用于同一协方差估计。"""
    def q(w):
        return variance(losses_for(returns, w))

    # bᵀΣb − aᵀΣa = (b−a)ᵀΣ(b+a)。用极化恒等式从方差算出每个交叉项。
    # 再除以两组标准差之和，得到标准差差额，乘 z 得到 VaR 差额。
    total = tuple(a + b for a, b in zip(BASE, EQUAL))
    scale = NormalDist().inv_cdf(1 - TAIL) / (math.sqrt(q(BASE)) + math.sqrt(q(EQUAL)))
    parts = []
    for j, (a, b) in enumerate(zip(BASE, EQUAL)):
        delta = tuple(b - a if i == j else 0 for i in range(len(total)))
        plus = tuple(t + d for t, d in zip(total, delta))
        minus = tuple(t - d for t, d in zip(total, delta))
        parts.append(scale * (q(plus) - q(minus)) / 4)
    return parts


def check_answers(results):
    # 书末答案只在此核验取整结果，不参与计算。
    targets = ((394_437, 693_536), (275_757, 315_926), (313_219, 358_844))
    for question, pair, expected in zip(("12.5", "13.8(a)", "13.8(b)"), results, targets):
        if tuple(round(x) for x in pair) != expected:
            raise ValueError(f"{question} 与书末答案不一致，请检查数据、持仓和参数。")


def main():
    parser = argparse.ArgumentParser(description="在同一组合上比较三种一日 99% 风险估计。")
    parser.add_argument("--limit", type=float, default=300_000, help="假设的 VaR 限额，单位为美元")
    parser.add_argument("--decay", type=float, help="追加一组 EWMA 衰减参数 λ，取值介于 0 和 1")
    args = parser.parse_args()
    if not math.isfinite(args.limit) or args.limit <= 0:
        parser.error("限额必须为有限正数。")
    if args.decay is not None and not 0 < args.decay < 1:
        parser.error("衰减参数须大于 0 且小于 1。")

    dates, returns = load_data()
    original = report(losses_for(returns, BASE))
    losses = losses_for(returns, EQUAL)
    current = report(losses)
    check_answers(current)

    print("2020-07-08 收盘  |  估计下一交易日的 99% VaR 与 ES  |  美元")
    print("总市值 1,000 万。按标普、富时、法国 CAC、日经顺序，从 40/30/10/20% 改为各 25%。")
    print(f"教学中假设一日 99% VaR 限额为 {args.limit:,.0f}。下表分别假定各模型是指定口径。")
    labels = ("12.5    历史模拟", "13.8(a) 正态，日期等权", "13.8(b) 正态，EWMA λ=0.94")
    for label, (old_var, old_es), (var, es) in zip(labels, original, current):
        print(f"\n{label}")
        print(f"  VaR  {old_var:>10,.0f} → {var:>10,.0f}    ES  {old_es:>10,.0f} → {es:>10,.0f}")
        print(f"  调仓后 VaR {'超过限额' if var > args.limit else '距限额尚余'} {abs(var - args.limit):,.0f} 美元。")
    print("\n六项结果均与书末答案一致（取整至美元）。")

    worst = sorted(range(len(losses)), key=losses.__getitem__, reverse=True)[:5]
    print("\n12.5  |  重放五个最差场景。前四项求平均得到 ES，第五项给出 VaR。")
    for rank, i in enumerate(worst, 1):
        print(f"  {rank}   场景 {i+1}   {dates[i]} → {dates[i+1]}    损失 {losses[i]:>10,.2f}")
    shock = returns[worst[0]]
    print("最差场景的损失来自")
    for name, w, r in zip(NAMES, EQUAL, shock):
        print(f"  {name:<11}  美元收益率 {r:>8.2%}    损失 {-w*r:>10,.2f}")
    print(f"若把第五项也计入均值，ES 变为 {mean(losses[i] for i in worst):,.0f} 美元。")

    print("\n13.8  |  两种正态模型只改变波动估计，不改变仓位或预测期。")
    print(f"  日期等权日损益标准差 {math.sqrt(pvariance(losses)):,.0f}，"
          f"EWMA 日损益标准差 {math.sqrt(ewma(losses, DECAY)):,.0f}。")
    print("调仓引起的 VaR 变化，按四个指数对称分摊。正数表示风险增加。")
    full = explain_shift(returns, pvariance)
    recent = explain_shift(returns, lambda x: ewma(x, DECAY))
    for name, x, y in zip(NAMES, full, recent):
        print(f"  {name:<11}  日期等权 {x:>+9,.0f}    EWMA {y:>+9,.0f}")
    print(f"  合计           日期等权 {sum(full):>+9,.0f}    EWMA {sum(recent):>+9,.0f}")
    if args.decay is not None:
        var, es = gaussian(ewma(losses, args.decay))
        print(f"  补充试验，保持四个等额仓位，λ={args.decay:g} 时 VaR {var:,.0f}，ES {es:,.0f}。")
    print("\n调仓后为何有的模型显示风险下降，另一个却上升？请向风险委员会解释。")
    print("先按事前指定的口径核对限额，再说明其他模型的预警和需要补做的压力测试。")


if __name__ == "__main__":
    main()
