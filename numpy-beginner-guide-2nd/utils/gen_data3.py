import numpy as np
import csv
from datetime import date, timedelta

rng = np.random.default_rng(42)

start = date(2011, 1, 3)
end = date(2015, 12, 31)

holidays = {
    (1, 1),
    (1, 17),
    (2, 21),
    (4, 22),
    (5, 30),
    (7, 4),
    (9, 5),
    (11, 24),
    (12, 25),
    (1, 2),
    (1, 16),
    (2, 20),
    (4, 6),
    (5, 28),
    (7, 4),
    (9, 3),
    (11, 22),
    (12, 25),
    (1, 1),
    (1, 21),
    (2, 18),
    (3, 29),
    (5, 27),
    (7, 4),
    (9, 2),
    (11, 28),
    (12, 25),
    (1, 1),
    (1, 20),
    (2, 17),
    (4, 18),
    (5, 26),
    (7, 4),
    (9, 1),
    (11, 27),
    (12, 25),
    (1, 1),
    (1, 19),
    (2, 16),
    (4, 3),
    (5, 25),
    (7, 3),
    (9, 7),
    (11, 26),
    (12, 25),
}

trading_days = []
d = start
while d <= end:
    if d.weekday() < 5 and (d.month, d.day) not in holidays:
        trading_days.append(d)
    d += timedelta(days=1)

n = len(trading_days)
S0, mu, sigma, dt = 336.0, 0.18, 0.30, 1 / 252.0

base_vol = sigma * np.sqrt(dt)
vol = base_vol * (0.7 + 0.6 * rng.random(n))
log_ret = (mu - 0.5 * sigma**2) * dt + vol * rng.standard_normal(n)
close = np.round(S0 * np.exp(np.cumsum(log_ret)), 2)

open_ = np.empty(n)
open_[0] = round(S0 * (1 + rng.normal(0, 0.005)), 2)
for i in range(1, n):
    open_[i] = round(close[i - 1] * (1 + rng.normal(0, 0.006)), 2)

high = np.empty(n)
low = np.empty(n)
for i in range(n):
    hi = max(open_[i], close[i])
    lo = min(open_[i], close[i])
    high[i] = round(hi * (1 + abs(rng.normal(0, 0.004))), 2)
    low[i] = round(lo * (1 - abs(rng.normal(0, 0.004))), 2)

volume = np.empty(n, dtype=int)
for i in range(n):
    prev = close[i - 1] if i > 0 else open_[i]
    ret_abs = abs(close[i] - prev) / prev
    trend = 1.0 + 0.15 * (i / n)
    volume[i] = int(5.0e7 * trend * (0.5 + 8 * ret_abs) * (0.7 + 0.6 * rng.random()))
volume = np.clip(volume, 5_000_000, 200_000_000)

with open("data3.csv", "w", newline="") as f:
    w = csv.writer(f)
    for i, dd in enumerate(trading_days):
        w.writerow(
            [
                "AAPL",
                dd.strftime("%d-%m-%Y"),
                "",
                f"{open_[i]:.2f}",
                f"{high[i]:.2f}",
                f"{low[i]:.2f}",
                f"{close[i]:.2f}",
                volume[i],
            ]
        )

print("已生成 data3.csv，共", n, "行")

# python gen_data3.py
