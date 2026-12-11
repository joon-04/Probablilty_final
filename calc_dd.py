"""각 시작일·보유기간의 '보유 중 가장 나빴던 때'(최저 평가액, 날짜)와 날짜 인덱스"""
import json, numpy as np
import common as c
d = c.load(); P = d["Adjusted Close"].values; idx = d.index
T, BUY, EV = c.start_grid(idx)
out = {}
for h, H in enumerate(c.HS):
    rows = []
    for t, e in zip(T, EV[:, h]):
        seg = P[t:e + 1]; k = int(np.argmin(seg))
        rows.append([int(round((seg[k] / P[t] - 1) * 1000)), idx[t + k].strftime("%Y%m"), idx[e].strftime("%Y%m%d")])
    out[str(H)] = rows
json.dump(out, open("/home/claude/calc/dd.json", "w"), separators=(",", ":"))
# sanity: big drawdowns
for lo, hi in [("2000-03-24", "2002-10-09"), ("2007-10-09", "2009-03-09"), ("2020-02-19", "2020-03-23"), ("2022-01-03", "2022-10-12"), ("1998-07-17", "1998-08-31"), ("2018-09-20", "2018-12-24"), ("2011-04-29", "2011-10-03"), ("2025-02-19", "2025-04-08")]:
    a = d.loc[lo:hi, "Adjusted Close"]; print(lo, hi, round((a.min() / a.iloc[0] - 1) * 100, 1))
