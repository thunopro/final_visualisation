"""Build the answers table and the number macros used on the slides from the data (no hand-typed numbers).
Run after src/run_all.py."""
from pathlib import Path
import pandas as pd

T = Path(__file__).resolve().parents[1] / "outputs" / "tables"
OUT = Path(__file__).resolve().parent / "tables"
OUT.mkdir(exist_ok=True)
AFTER = r"\cellcolor{tint}"          # light tint = after ChatGPT
HI = lambda x: rf"\slab{{{x}}}"      # yellow = the key number of the slide


def write(name, body):
    (OUT / f"{name}.tex").write_text(body)


# ---------- Answers table: before and after windows (36 months each) and January-September 2026
P = Path(__file__).resolve().parents[1] / "data" / "processed" / "arxiv_clean.parquet"
dd = pd.read_parquet(P, columns=["period", "month", "field", "primary", "is_cross", "n_authors", "mentions_llm"])
G = {Bp_: dd[dd.period == Bp_] for Bp_ in ("earlier (Dec16-Nov19)", "before (Dec19-Nov22)", "after (Dec22-Nov25)")}
G["y2026"] = dd[pd.to_datetime(dd.month).dt.year == 2026]
MON = {"earlier (Dec16-Nov19)": 36, "before (Dec19-Nov22)": 36, "after (Dec22-Nov25)": 36, "y2026": 9}
Ep, Bp, Ap, Xp = "earlier (Dec16-Nov19)", "before (Dec19-Nov22)", "after (Dec22-Nov25)", "y2026"
w = pd.read_csv(T / "Q1b_monthly_by_period.csv").set_index("period")
r0 = lambda x: f"{x:.0f}\\%"          # whole percent on slides
h100 = lambda x: f"{round(x, -2):,.0f}"  # nearest hundred
def by(fn):
    return [fn(G[p_]) for p_ in (Ep, Bp, Ap, Xp)]
cs = lambda g: g[g.field == "Computer science"]
ind = [
    ("RQ1", "New papers a month", [h100(len(G[p_]) / MON[p_]) for p_ in (Ep, Bp, Ap, Xp)], None),
    ("RQ2", "Computer science share", by(lambda g: r0((g.field == "Computer science").mean() * 100)), None),
    ("RQ2", "AI topics share of arXiv", by(lambda g: r0(g.primary.isin(["cs.LG", "cs.CV", "cs.CL", "cs.AI", "cs.RO", "cs.NE"]).mean() * 100)), None),
    ("RQ2", "CS papers that mention language models", by(lambda g: r0(cs(g).mentions_llm.mean() * 100)), None),
    ("RQ3", "Single-author papers", by(lambda g: r0((g.n_authors == 1).mean() * 100)), None),
    ("RQ3", "CS papers with 10+ authors", by(lambda g: r0((cs(g).n_authors >= 10).mean() * 100)), None),
]
rows, last = [], None
for rq, lab_, v, k in ind:
    if last and rq != last:
        rows.append(r"\midrule")
    v = list(v)
    if k is not None:
        v[k] = HI(v[k])
    rq_cell = rf"\textcolor{{cblue}}{{\bfseries {rq}}}" if rq != last else ""
    rows.append(f"{rq_cell} & {lab_} & {v[0]} & {v[1]} & {AFTER}{v[2]} & {v[3]}\\\\")
    last = rq
write("answers", r"""\begin{tabular}{@{}llrrrr@{}}
\toprule
 & Indicator & Earlier & Before & \cellcolor{tint}After & 2026\\
 & & {\footnotesize Dec 2016 -- Nov 2019} & {\footnotesize Dec 2019 -- Nov 2022} & \cellcolor{tint}{\footnotesize Dec 2022 -- Nov 2025} & {\footnotesize Jan -- Sep 2026}\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}""")
print("answers table written")

# ---------- numbers quoted on the slides (LaTeX macros)
raw_n = int(pd.read_csv(T / "P2_cleaning_steps.csv").papers.iloc[0])
mac = {"NrawM": f"{raw_n / 1e6:.1f}", "NcleanM": f"{len(dd) / 1e6:.1f}"}
(OUT / "numbers.tex").write_text("".join(rf"\newcommand{{\{k}}}{{{v}}}" + "\n" for k, v in mac.items()))
print(mac)

# ---------- Exploring the data: first-look tables (all papers pooled, Dec 2016 - Sep 2026)
import numpy as np
e = pd.read_parquet(P, columns=["month", "year", "field", "primary", "n_authors", "mentions_llm"])
pct = lambda x: f"{x:.0f}\\%"
AI = ["cs.LG", "cs.CV", "cs.CL", "cs.AI", "cs.RO", "cs.NE"]

# papers per year, every other year
yr = e.groupby("year").size()
Y = [2017, 2019, 2021, 2023, 2025]
write("eda_years", r"""\begin{tabular}{@{}l""" + "r" * len(Y) + r"""@{}}
\toprule
Year & """ + " & ".join(map(str, Y)) + r"""\\
\midrule
Papers & """ + " & ".join(f"{yr[y]/1000:.0f}k" for y in Y) + r"""\\
\bottomrule
\end{tabular}""")

ORDER = ["Computer science", "Physics", "Mathematics", "Other fields"]
fr = [rf"{f} & {pct((e.field == f).mean() * 100)}\\" for f in ORDER]
write("eda_fields", r"""\begin{tabular}{@{}lr@{}}
\toprule
Field & Share\\
\midrule
""" + "\n".join(fr) + r"""
\bottomrule
\end{tabular}""")

NAME = {"cs.CV": "Computer vision", "cs.LG": "Machine learning", "cs.CL": "Language", "quant-ph": "Quantum physics"}
top = e.primary.value_counts().head(4)
write("eda_top", r"""\begin{tabular}{@{}lr@{}}
\toprule
Topic & Share\\
\midrule
""" + "\n".join(rf"{NAME.get(k, k)} & {pct(v / len(e) * 100)}\\" for k, v in top.items()) + rf"""
\midrule
All AI topics & {pct(e.primary.isin(AI).mean() * 100)}\\
Mention LLMs & {pct(e.mentions_llm.mean() * 100)}\\
\bottomrule
\end{{tabular}}""")

bins = pd.cut(e.n_authors, [0, 1, 3, 9, np.inf], labels=["1 author", "2--3 authors", "4--9 authors", "10+ authors"]).value_counts(normalize=True) * 100
write("eda_teams", r"""\begin{tabular}{@{}lr@{}}
\toprule
Team size & Share\\
\midrule
""" + "\n".join(rf"{k} & {pct(bins[k])}\\" for k in ["1 author", "2--3 authors", "4--9 authors", "10+ authors"]) + rf"""
\midrule
Median team & {e.n_authors.median():.0f} authors\\
Largest team & {e.n_authors.max():,} authors\\
\bottomrule
\end{{tabular}}""")

# seasonality: each month as % of its year's monthly average, 2017-2025
mon = e.groupby("month").size()
mon.index = pd.PeriodIndex(mon.index.astype(str), freq="M")
s_ = mon[(mon.index.year >= 2017) & (mon.index.year <= 2025)].to_frame("n")
s_["yr"], s_["m"] = s_.index.year, s_.index.month
rel = (s_.n / s_.groupby("yr").n.transform("mean") * 100).groupby(s_.m).mean()
M = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
cell = lambda k: (HI if rel[k] in (rel.min(), rel.max()) else str)(f"{rel[k]:.0f}")
write("eda_months", r"""\begin{tabular}{@{}l""" + "r" * 12 + r"""@{}}
\toprule
Month & """ + " & ".join(M) + r"""\\
\midrule
\% of an average month & """ + " & ".join(cell(k) for k in range(1, 13)) + r"""\\
\bottomrule
\end{tabular}""")
mac2 = {"SeaJan": f"{rel[1]:.0f}", "SeaAug": f"{rel[8]:.0f}", "SeaOct": f"{rel[10]:.0f}"}
with open(OUT / "numbers.tex", "a") as fh:
    fh.write("".join(rf"\newcommand{{\{k}}}{{{v}}}" + "\n" for k, v in mac2.items()))
print("EDA tables written")
