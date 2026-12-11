"""존버 계산기용 데이터: 679개 시작일 × 보유기간 5개 × (일시, 분할, 예금, 물가) 수익률 + 블록 부트스트랩 범위 + 정규 근사"""
import json, numpy as np
import common as c
d = c.load(); P, RF, CPI = (d[k].values for k in ("Adjusted Close", "Risk Free Return", "CPI"))
T, BUY, EV = c.start_grid(d.index)
rs = json.load(open("out/results_sub.json")); r31 = json.load(open("out/results_31.json"))
dates = [d.index[t].strftime("%Y%m%d") for t in T]
shares = sum((1/3) / P[BUY[:, j]] for j in range(3))
R = {}
for h, H in enumerate(c.HS):
    pe = P[EV[:, h]]
    lump = pe / P[T] - 1; dca = pe * shares - 1
    rf = RF[EV[:, h]] / RF[T] - 1; inf = CPI[EV[:, h]] / CPI[T] - 1
    R[H] = [[int(round(v * 10000)) for v in arr] for arr in (lump, dca, rf, inf)]
# 정규 근사 (일시매수): 기준을 뺀 하루 로그 초과수익률로 Φ(-nμ/(σ√n))
lx = np.diff(np.log(P)); lrf = np.diff(np.log(RF)); lcpi = np.diff(np.log(CPI))
normal = {}
for h, H in enumerate(c.HS):
    n = int(round((EV[:, h] - T).mean()))
    out = {}
    for name, e in (("loss", lx), ("deposit", lx - lrf), ("real", lx - lcpi)):
        out[name] = float(c.Phi(-e.mean() * n / (e.std(ddof=1) * np.sqrt(n))))
    out["loss"] = r31["loss"][str(H)]["naive"]   # 포스터와 같은 값 (n = 실제 평균 거래일 수)
    normal[H] = out
ci = {k: [round(v["lo"], 4), round(v["hi"], 4)] for k, v in rs["table"].items()}
blk = {H: rs["decomp"][str(H)]["c_block"] for H in c.HS}
J = {"dates": dates, "H": c.HS, "R": {str(k): v for k, v in R.items()}, "normal": {str(k): v for k, v in normal.items()},
     "ci": ci, "block": {str(k): v for k, v in blk.items()}}
open("/home/claude/calc/data.json", "w").write(json.dumps(J, separators=(",", ":")))
print(len(dates), {H: round(normal[H]["loss"]*100, 1) for H in c.HS}, round(r31["loss"]["12"]["naive"]*100, 1))
# sanity: actual loss fractions
for h, H in enumerate(c.HS):
    a = np.array(R[H][0]) < 0
    print(H, round(a.mean()*100, 1), rs["table"][f"lump|{H}|loss"]["actual"]*100)
