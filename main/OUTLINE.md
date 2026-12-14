# Outline: what each slide and each page says

## Slides (`slides/slides.pdf`, 20 slides, about 11 minutes)

Each slide makes one point. The title states the point; the chart or table is the evidence; a yellow **Answer** line closes each research question.

| # | Section | Title (the point) | Evidence |
|---|---|---|---|
| 1 | — | Research on arXiv before and after ChatGPT | Name, student ID, class |
| 2 | Why this question | ChatGPT can help researchers at every step. Did research itself change? | What we know vs what we do not know |
| 3 | Questions | We ask three questions about arXiv | RQ1 Volume, RQ2 Fields, RQ3 Authors |
| 4 | The data | Our data: one row for every paper on arXiv | 3.2 million rows, 14 columns, 1991–2026, CC0; one example record |
| 5 | The data | After cleaning, we keep two million papers | 3.2 million → 2.0 million; matches arXiv's official counts within 0.3% |
| 6 | Exploring the data | A first look at the two million papers | Tables: papers per year, fields, topics (AI, LLM mentions), team sizes |
| 7 | Exploring the data | Papers by month of the year | Tiles: January, August, October; month-of-year table |
| 8 | Exploring the data | Four lessons from the data shape our method | In the data → so in the analysis |
| 9 | Method | We compare three-year periods around ChatGPT | Timeline of Earlier / Before / After / 2026; same months Dec–Nov |
| 10 | Method | Four steps turn two million papers into answers | Each paper → each month → each period → compare; a change is new only if bigger than the old trend |
| 11 | RQ1 Volume | Each three-year period had about a third more papers than the one before | Monthly papers with period averages (Q1b) |
| 12 | RQ1 Volume | arXiv grew at its old pace after ChatGPT, then jumped by almost a third in 2026 | Papers per year; 2026 vs same months of 2025 (Q1a). **Answer RQ1** |
| 13 | RQ2 Fields | Computer science has grown steadily towards half of arXiv | Field mix by year (Q2a) |
| 14 | RQ2 Fields | AI topics grew from a tenth of arXiv to a third | Field mix with AI topics apart (Q2e) |
| 15 | RQ2 Fields | One in four computer science papers now mentions large language models | LLM mentions by field (Q2d). **Answer RQ2** |
| 16 | RQ3 Authors | Teams of four to nine authors became the most common by 2023 | Team-size mix by year (Q3a) |
| 17 | RQ3 Authors | Large CS teams grew from 3% to 8% of papers, and single authors came back in 2026 | Single authors and 10+ author teams by field (Q3b). **Answer RQ3** |
| 18 | Putting it together | The three answers in one table | Earlier / before / after / 2026, rounded numbers |
| 19 | Limits | What this study cannot tell us | Not causal; arXiv only |
| 20 | — | Thank you | Questions are welcome |

"AI topics" = primary category cs.LG, cs.CV, cs.CL, cs.AI, cs.RO or cs.NE. "Mentions LLMs" = title or abstract contains "large language model(s)", "LLM(s)", "ChatGPT" or "GPT-3/4" (`src/10_arxiv_build.py`).

A 49-row sample of the data, raw columns plus derived variables, is in `data/sample/arxiv_sample.csv`.

The speaker script (Vietnamese) with timings and likely questions is `slides/speaker_script_vi.md`.

## Report (`paper/main.pdf`, IEEE conference format, 5 pages)

Written like the slides: plain sentences and a few rounded numbers; exact values are in the figures and `outputs/tables/`.

| Page | Sections | What it says | Figures and tables |
|---|---|---|---|
| 1 | Abstract; I. Introduction and Related Work; II.A Data source; II.B Preparation | Wording of papers changed after ChatGPT; nobody has tracked volume, fields and team size together. Three RQs; descriptive, not causal. The arXiv Dataset, the columns used, and cleaning to about two million papers. | Table I: columns used |
| 2 | II.C Exploratory analysis; II.D Technique; III.A RQ1; III.B RQ2 | Seasonality and skewed author counts shape the method; four-step technique with a worked example. RQ1: two flat years, then fast growth; about a third more papers a month. RQ2: CS towards half of arXiv (an old trend), AI and language topics grow fastest, one in four CS papers mentions LLMs. | Fig. 1 validation; Fig. 2 seasonality |
| 3 | III.C RQ3; III.D Synthesis; IV. Discussion | Teams of 4–9 most common; large CS teams from about 3% to 8%; single authors back in 2026. Which trends sped up, continued or reversed. Possible readings (untested) and limits. | Fig. 3 technique diagram; Figs. 4–5 RQ1 |
| 4 | V. Conclusion; Data, code and use of AI | The answer to each RQ in one sentence; how to reproduce; use of AI. | Figs. 6–9: categories, AI topics, LLM mentions, team size |
| 5 | References | 14 references | Fig. 10 single authors and large teams; Fig. 11 synthesis |

## Where each figure comes from

| Figure | Script | Used in |
|---|---|---|
| P1, P3 (P2 profile only) | `src/12_profiling_preparation.py` | paper Fig. 1 (slide 5 is drawn in LaTeX) |
| E2, E4 (E1, E3, E5 extra EDA) | `src/13_eda.py` | slide 6; paper Fig. 2 |
| D1 technique diagram | `src/14_technique_diagram.py` | paper Fig. 3 (slide 7 is drawn in LaTeX) |
| Q1a–Q3b, S1 | `src/17_rq_volume_fields_authors.py` | slides 8–14; paper Figs. 4–11 |
