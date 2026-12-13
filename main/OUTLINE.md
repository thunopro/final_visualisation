# Outline: what each slide and each page says

## Slides (`slides/slides.pdf`, 16 slides, about 11 minutes)

Each slide makes one point. The title states the point; the chart is the evidence; a yellow **Answer** line closes each research question.

| # | Section | Title (the point) | Evidence |
|---|---|---|---|
| 1 | — | Research on arXiv before and after ChatGPT | Name, student ID, class |
| 2 | Why this question | ChatGPT can help researchers at every step. Did research itself change? | What we know vs what we do not know |
| 3 | Questions | We ask three questions about arXiv | RQ1 Volume, RQ2 Fields, RQ3 Authors |
| 4 | The data | Our data: one row for every paper on arXiv | 3.2 million rows, 14 columns, 1991–2026, CC0; columns used, example record, what each becomes |
| 5 | The data | After cleaning, we keep two million papers | 3.2 million → 2.0 million; counts match arXiv's official figures |
| 6 | Exploring the data | Papers follow a yearly cycle, and a few have huge author lists | Seasonality (E2); author counts (E4a) |
| 7 | Method | We compare three equal windows of 36 months around ChatGPT | Earlier / Before / After / 2026; monthly averages; a change is new only if it differs from the old trend |
| 8 | RQ1 Volume | Each window had about a third more papers than the one before | Monthly papers with window averages (Q1b) |
| 9 | RQ1 Volume | Growth paused in 2021 and 2022, then came back at about 15% a year | Papers per year (Q1a). **Answer RQ1** |
| 10 | RQ2 Fields | Computer science has grown steadily towards half of arXiv | Field mix by year (Q2a) |
| 11 | RQ2 Fields | AI topics grew from a tenth of arXiv to a third | Field mix with AI topics apart (Q2e) |
| 12 | RQ2 Fields | One in four computer science papers now mentions large language models | LLM mentions by field (Q2d). **Answer RQ2** |
| 13 | RQ3 Authors | Teams of four to nine authors became the most common by 2023 | Team-size mix by year (Q3a) |
| 14 | RQ3 Authors | Large CS teams grew from 2% to 8% of papers, and single authors came back in 2026 | Single authors and 10+ author teams by field (Q3b). **Answer RQ3** |
| 15 | Putting it together | The three answers in one table | Earlier / before / after / 2026, rounded numbers |
| 16 | Limits | What this study cannot tell us | Not causal; arXiv only; 2026 incomplete. Thank you |

"AI topics" = primary category cs.LG, cs.CV, cs.CL, cs.AI, cs.RO or cs.NE. "Mentions LLMs" = title or abstract contains "large language model(s)", "LLM(s)", "ChatGPT" or "GPT-3/4" (`src/10_arxiv_build.py`).

A 49-row sample of the data, raw columns plus derived variables, is in `data/sample/arxiv_sample.csv`.

The speaker script (Vietnamese) with timings and likely questions is `slides/speaker_script_vi.md`.

## Report (`paper/main.pdf`, IEEE conference format, 5 pages)

Written like the slides: plain sentences and a few rounded numbers; exact values are in the figures and `outputs/tables/`.

| Page | Sections | What it says | Figures and tables |
|---|---|---|---|
| 1 | Abstract; I. Introduction and Related Work; II.A Data source; II.B Preparation | Wording of papers changed after ChatGPT; nobody has tracked volume, fields and team size together. Three RQs; descriptive, not causal. The arXiv Dataset, the columns used, and cleaning to about two million papers. | Table I: columns used |
| 2 | II.C Exploratory analysis; II.D Technique; III.A RQ1; III.B RQ2 | Seasonality and skewed author counts shape the method; four-step technique with a worked example. RQ1: two flat years, then fast growth; about a third more papers a month. RQ2: CS towards half of arXiv (an old trend), AI and language topics grow fastest, fewer papers list a second category. | Fig. 1 validation; Fig. 2 seasonality |
| 3 | III.C RQ3; III.D Synthesis; IV. Discussion | Teams of 4–9 most common; large CS teams from about 3% to 8%; single authors back in 2026. Which trends sped up, continued or reversed. Possible readings (untested) and limits. | Fig. 3 technique diagram; Figs. 4–5 RQ1 |
| 4 | V. Conclusion; Data, code and use of AI | The answer to each RQ in one sentence; how to reproduce; use of AI. | Figs. 6–9: field mix, categories, cross-listing, team size |
| 5 | References | 15 references | Fig. 10 single authors and large teams; Fig. 11 synthesis |

## Where each figure comes from

| Figure | Script | Used in |
|---|---|---|
| P1, P3 (P2 profile only) | `src/12_profiling_preparation.py` | paper Fig. 1 (slide 5 is drawn in LaTeX) |
| E2, E4 (E1, E3, E5 extra EDA) | `src/13_eda.py` | slide 6; paper Fig. 2 |
| D1 technique diagram | `src/14_technique_diagram.py` | paper Fig. 3 (slide 7 is drawn in LaTeX) |
| Q1a–Q3b, S1 | `src/17_rq_volume_fields_authors.py` | slides 8–14; paper Figs. 4–11 |
