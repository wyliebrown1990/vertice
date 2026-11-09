"""Reproducible odds model: Vertice vs Omnea (as of 9 Nov 2026).

Same method as research_notes/Vertice competitive landscape/odds_model.py:
generic Series B/C 10-yr priors -> 5-yr realisation -> company-specific
multipliers -> renormalise to 100%.

Bucket thresholds are relative to each company's LAST VALUATION (V):
  A  IPO
  B  strategic sale >= V           (Vertice V ~ $500M reported; Omnea V ~ $250M, analyst midpoint of $200-300M estimates)
  C1 sale at ~0.5V-V               (Vertice $250-500M; Omnea ~$125-250M)
  C2 preference-protected sale < ~0.5V
  D  PE buyout
  E  still private at 5 yrs
  F  shutdown / fire sale / acqui-hire
All priors, multipliers and ARR ranges are ANALYST ESTIMATES, not disclosed data.
"""
buckets = ["A", "B", "C1", "C2", "D", "E", "F"]

# ---- Step 1: generic prior (identical to the Oct 2026 Vertice model) ----
prior10 = {"IPO": 4.5, "StratGood": 20, "PE": 7.5, "BelowPref": 20, "Shut": 20}
real = {"IPO": 0.33, "StratGood": 0.6, "PE": 0.6, "BelowPref": 0.6, "Shut": 0.6}
p5 = {k: prior10[k] * real[k] for k in real}
base = {
    "A": p5["IPO"],
    "B": p5["StratGood"] * 0.5,
    "C1": p5["StratGood"] * 0.5,
    "C2": p5["BelowPref"] * 0.5,
    "D": p5["PE"],
    "F": p5["BelowPref"] * 0.5 + p5["Shut"],
}
base["E"] = 100 - sum(base.values())


def C(m):
    return {"C1": m, "C2": m}


# ---- Step 2: factors. Vertice factors 1-8 are UNCHANGED from Oct 2026; 9-10 are the Oct-Nov 2026 update ----
V_ORIG = {
    "base": [
        ("1 Founders' 2 strategic exits", {"B": 1.3, **C(1.3), "F": 0.8}),
        ("2 Growth evidence (Sifted 2025 #1, 13x)", {"A": 1.5, "B": 1.4, "F": 0.7}),
        ("3 Consolidator post-Vendr", {"B": 1.3, **C(1.1), "F": 1.1}),
        ("4 Capital vs peers / no 2026 round", {"A": 0.7, "F": 1.15}),
        ("5 Ramp/Zip/Coupa pressure", {"A": 0.6, "B": 0.8, "F": 1.2}),
        ("6 2026 multiple compression", {"A": 0.6, "B": 0.7, **C(1.2), "D": 1.2}),
        ("7 UK/Europe exit environment", {"A": 0.8, "B": 0.9}),
        ("8 Active category M&A", {"B": 1.2, **C(1.3), "D": 1.1, "E": 0.85}),
    ],
    "low": [
        ("1", {"B": 1.2, **C(1.2), "F": 0.9}),
        ("2", {"A": 1.0, "B": 1.15, "F": 0.9}),
        ("3", {"B": 1.1, **C(1.1), "F": 1.25}),
        ("4", {"A": 0.6, "F": 1.3}),
        ("5", {"A": 0.5, "B": 0.65, "F": 1.4}),
        ("6", {"A": 0.5, "B": 0.6, **C(1.2), "D": 1.2}),
        ("7", {"A": 0.7, "B": 0.85}),
        ("8", {"B": 1.1, **C(1.2), "D": 1.1, "E": 0.9}),
    ],
    "high": [
        ("1", {"B": 1.4, **C(1.3), "F": 0.7}),
        ("2", {"A": 2.0, "B": 1.6, "F": 0.6}),
        ("3", {"B": 1.5, **C(1.1), "F": 1.0}),
        ("4", {"A": 0.8, "F": 1.05}),
        ("5", {"A": 0.8, "B": 0.9, "F": 1.1}),
        ("6", {"A": 0.9, "B": 0.9, **C(1.1), "D": 1.1}),
        ("7", {"A": 0.9, "B": 1.0}),
        ("8", {"B": 1.3, **C(1.3), "D": 1.1, "E": 0.8}),
    ],
}
V_UPDATE = {
    "base": [
        ("9 Sifted 2026 #47 (2-yr CAGR well below 2025's 689%)", {"A": 0.85, "B": 0.9, "F": 1.1}),
        ("10 P2P launch + EcoVadis partnership (Oct 2026)", {"B": 1.05, **C(1.05), "F": 0.95}),
    ],
    "low": [
        ("9", {"A": 0.75, "B": 0.85, "F": 1.2}),
        ("10", {"B": 1.0, **C(1.0), "F": 1.0}),
    ],
    "high": [
        ("9", {"A": 0.95, "B": 0.95, "F": 1.05}),
        ("10", {"B": 1.1, **C(1.05), "F": 0.9}),
    ],
}
VERTICE = {s: V_ORIG[s] + V_UPDATE[s] for s in V_ORIG}

OMNEA = {
    "base": [
        ("1 Founders: early Tessian execs (Proofpoint exit); first-time founders", {"B": 1.1, **C(1.1), "F": 0.9}),
        ("2 Growth evidence (>3x three yrs running; Sifted 2026 #8)", {"A": 1.8, "B": 1.5, "F": 0.6}),
        ("3 Enterprise orchestration position; no owned data (Tropic-dependent)", {"B": 1.2, **C(1.1), "F": 1.0}),
        ("4 Capital: ~$75M, B round 14 mo old, Insight/Khosla can lead C", {"A": 0.85, "F": 1.0}),
        ("5 Zip/Coupa/ORO pressure (Ramp less relevant)", {"A": 0.6, "B": 0.8, "F": 1.2}),
        ("6 2026 multiples (milder: high-growth AI-native premium)", {"A": 0.7, "B": 0.85, **C(1.2), "D": 1.2}),
        ("7 UK/Europe exit environment (offset by US build-out)", {"A": 0.8, "B": 0.9}),
        ("8 Active category M&A", {"B": 1.2, **C(1.3), "D": 1.1, "E": 0.85}),
        ("9 Hyper-scaling execution risk (~8x staff in ~20 mo; US + 4 EU GMs)", {"B": 0.95, "F": 1.1}),
    ],
    "low": [
        ("1", {"B": 1.0, **C(1.0), "F": 1.0}),
        ("2", {"A": 1.2, "B": 1.15, "F": 0.85}),
        ("3", {"B": 1.0, **C(1.1), "F": 1.15}),
        ("4", {"A": 0.7, "F": 1.15}),
        ("5", {"A": 0.5, "B": 0.65, "F": 1.4}),
        ("6", {"A": 0.5, "B": 0.6, **C(1.2), "D": 1.2}),
        ("7", {"A": 0.7, "B": 0.85}),
        ("8", {"B": 1.1, **C(1.2), "D": 1.1, "E": 0.9}),
        ("9", {"B": 0.9, "F": 1.25}),
    ],
    "high": [
        ("1", {"B": 1.2, **C(1.2), "F": 0.8}),
        ("2", {"A": 2.5, "B": 1.9, "F": 0.5}),
        ("3", {"B": 1.4, **C(1.1), "F": 0.9}),
        ("4", {"A": 1.0, "F": 0.9}),
        ("5", {"A": 0.8, "B": 0.9, "F": 1.1}),
        ("6", {"A": 0.9, "B": 0.95, **C(1.1), "D": 1.1}),
        ("7", {"A": 0.9, "B": 1.0}),
        ("8", {"B": 1.3, **C(1.3), "D": 1.1, "E": 0.8}),
        ("9", {"B": 1.0, "F": 1.0}),
    ],
}

# Common-dollar yardstick: P(exit >= $500M).
# Vertice: A + B + 0.5*D (as in Oct 2026). Omnea: A + 0.6*B + 0.25*D (assumption: 60% of
# Omnea's >=~$250M strategic sales and 25% of its PE buyouts clear $500M by 2031).
def ge500(name, n):
    if name == "Vertice":
        return n["A"] + n["B"] + 0.5 * n["D"]
    return n["A"] + 0.6 * n["B"] + 0.25 * n["D"]


def run(name, scen, verbose=True):
    out = {}
    for s, fs in scen.items():
        mult = {b: 1.0 for b in buckets}
        for _, f in fs:
            for b, m in f.items():
                mult[b] *= m
        raw = {b: base[b] * mult[b] for b in buckets}
        tot = sum(raw.values())
        n = {b: 100 * raw[b] / tot for b in buckets}
        succ = n["A"] + n["B"] + n["C1"] + n["D"]
        atabove = n["A"] + n["B"] + 0.5 * n["D"]
        out[s] = dict(n=n, mult=mult, raw=raw, tot=tot, succ=succ, atabove=atabove,
                      ge500=ge500(name, n), anyexit=100 - n["E"])
        if verbose:
            print(f"\n== {name} {s}  raw total {tot:.2f}")
            for b in buckets:
                print(f"  {b:3s} prior {base[b]:5.2f}  mult {mult[b]:5.3f}  raw {raw[b]:6.2f}  norm {n[b]:5.1f}")
            print(f"  success {succ:.1f} | at/above last val {atabove:.1f} | >= $500M {out[s]['ge500']:.1f} | "
                  f"any exit {100-n['E']:.1f} | success|exit {100*succ/(100-n['E']):.1f}")
    return out


print("generic 5-yr prior", {k: round(v, 1) for k, v in base.items()})
print("generic success", round(base["A"] + base["B"] + base["C1"] + base["D"], 1))
v = run("Vertice", VERTICE)
o = run("Omnea", OMNEA)
vo = run("Vertice-Oct2026-unchanged", V_ORIG, verbose=False)
print("\nCheck: Oct 2026 Vertice base success %.1f, at/above %.1f" % (vo["base"]["succ"], vo["base"]["atabove"]))

print("\n== Head-to-head relative likelihood of reaching a >= $500M exit (base/low/high)")
for s in ["base", "low", "high"]:
    pv, po = v[s]["ge500"], o[s]["ge500"]
    print(f"  {s}: Vertice {pv:.1f}  Omnea {po:.1f}  -> Omnea share {100*po/(po+pv):.0f}%")

# ---- Weighted scorecard (scores 1-10; analyst judgement) ----
factors = [
    # name, weight, Omnea, Vertice
    ("Growth rate (recent, dated disclosures)", 15, 9, 5),
    ("Scale / ARR estimate", 12, 5, 7),
    ("Capital raised & runway", 10, 7, 6),
    ("Valuation-to-ARR hurdle", 10, 8, 4),
    ("Investor quality", 8, 9, 7),
    ("Founder track record", 8, 6, 9),
    ("Product breadth / differentiation", 12, 7, 8),
    ("Market position / analyst recognition", 8, 6, 8),
    ("Customer quality", 9, 8, 7),
    ("Competitive exposure to Zip/Ramp/Coupa (10 = least exposed)", 8, 5, 4),
]
assert sum(f[1] for f in factors) == 100
so = sum(w * a for _, w, a, _ in factors) / 100
sv = sum(w * b for _, w, _, b in factors) / 100
print(f"\nScorecard: Omnea {so:.2f}  Vertice {sv:.2f}")
alt = {  # weight sensitivities
    "Durability (scale, founders, analysts x2; growth x0.5)": {1: 2, 5: 2, 7: 2, 0: 0.5},
    "Momentum (growth, hurdle x2)": {0: 2, 3: 2},
    "Equal weights": "eq",
}
for k, mod in alt.items():
    if mod == "eq":
        w = [10] * len(factors)
    else:
        w = [f[1] * mod.get(i, 1) for i, f in enumerate(factors)]
    tw = sum(w)
    a = sum(wi * f[2] for wi, f in zip(w, factors)) / tw
    b = sum(wi * f[3] for wi, f in zip(w, factors)) / tw
    print(f"  {k}: Omnea {a:.2f}  Vertice {b:.2f}")

# ---- Implied valuation hurdle ----
mults = [3.2, 4.0, 6.2, 8.5, 10.0]
print("\nImplied EV at 2026 multiples ($M)")
for nm, arrs in [("Omnea (est.)", [25, 40, 60]), ("Vertice (est.)", [40, 60, 80])]:
    for a in arrs:
        print(f"  {nm} ARR ${a}M: " + "  ".join(f"{m}x=${a*m:.0f}M" for m in mults))
for nm, val in [("Omnea $200M", 200), ("Omnea $250M", 250), ("Omnea $300M", 300), ("Vertice $500M", 500)]:
    print(f"  ARR needed for {nm}: " + "  ".join(f"{m}x=${val/m:.0f}M" for m in mults))
import math
print("\nYears to grow into mark at 4.0x")
for nm, a0, val, gs in [("Omnea", 40, 250, [3.0, 2.0, 1.5]), ("Vertice", 60, 500, [1.5, 1.4, 1.3])]:
    need = val / 4.0
    for g in gs:
        print(f"  {nm} from ${a0}M to ${need:.1f}M at {g}x/yr: {math.log(need/a0)/math.log(g):.1f} yrs")

print("\nARR crossover (illustrative): Omnea $40M decelerating 2.0/1.6/1.4/1.3; Vertice $60M at 1.35/1.3/1.25/1.25")
og, vg = [2.0, 1.6, 1.4, 1.3], [1.35, 1.3, 1.25, 1.25]
oa, va = 40.0, 60.0
for yr, (g1, g2) in enumerate(zip(og, vg), start=2027):
    oa *= g1; va *= g2
    print(f"  {yr}: Omnea ${oa:.0f}M  Vertice ${va:.0f}M")

# ---- >= $500M sensitivity for Omnea (share of B and D clearing $500M) ----
print("\nOmnea >= $500M sensitivity (base case)")
nb = o["base"]["n"]
for sb, sd in [(0.4, 0.15), (0.6, 0.25), (0.8, 0.5)]:
    print(f"  {int(sb*100)}% of B, {int(sd*100)}% of D: {nb['A'] + sb*nb['B'] + sd*nb['D']:.1f}%")

# ---- ARR trajectory Monte Carlo (all inputs are analyst assumptions) ----
import random
random.seed(20261109)
N, wins = 100_000, 0
for _ in range(N):
    oa, va = random.uniform(25, 60), random.uniform(40, 80)          # Nov 2026 ARR estimates ($M)
    og, vg = random.uniform(1.6, 2.6), random.uniform(1.2, 1.6)      # 2027 growth multiple
    for _y in range(3):                                              # 2027, 2028, 2029
        oa *= og; va *= vg
        og = 1 + (og - 1) * 0.7; vg = 1 + (vg - 1) * 0.85            # deceleration
    wins += oa > va
p_cross = 100 * wins / N
print(f"\nP(Omnea ARR > Vertice ARR at end-2029) = {p_cross:.0f}%")

score_share = 100 * so / (so + sv)
ge_share = 100 * o["base"]["ge500"] / (o["base"]["ge500"] + v["base"]["ge500"])
comp = (score_share + p_cross + ge_share) / 3
print(f"Composite head-to-head (Omnea share): scorecard {score_share:.0f}% | ARR crossover {p_cross:.0f}% | "
      f">=$500M exit {ge_share:.0f}%  -> mean {comp:.0f}%  (Vertice {100-comp:.0f}%)")
