"""Copy the figures used on the slides, without the printed chart title and source line
(the slide headline states the finding). Run after src/run_all.py."""
from pathlib import Path
import numpy as np
from PIL import Image

SRC = Path(__file__).resolve().parents[1] / "outputs" / "figures"
DST = Path(__file__).resolve().parent / "fig"
DST.mkdir(exist_ok=True)
for name in ["P1_cleaning_flow", "E2_seasonality", "E4_distributions", "Q1a_yearly_papers", "Q2a_field_mix",
             "Q2b_category_change", "Q2c_crosslisting", "Q2d_llm_mentions", "Q1b_monthly_windows", "Q2e_ai_topics_mix", "Q3a_team_size", "Q3b_solo_and_large_teams"]:
    im = Image.open(SRC / f"{name}.png").convert("RGB")
    ink = (np.asarray(im).min(axis=2) < 200).any(axis=1)   # rows containing any dark pixel
    rows = np.where(ink)[0]
    top = rows[0]
    end = top
    while end < len(ink) and ink[end]:                     # the title band
        end += 1
    bot = rows[-1]                                          # the small "Source:" line at the bottom
    while bot > 0 and ink[bot]:
        bot -= 1
    im.crop((0, max(end + 4, 0), im.width, bot)).save(DST / f"{name}.png")
    print(name, "cropped", end, "px")

# E4: left panel only (author counts) for the slide
e4 = Image.open(DST / "E4_distributions.png")
e4.crop((0, 0, e4.width // 2, e4.height)).save(DST / "E4a_authors.png")

# P3: validation chart has a title but no source line, so crop the title band only
p3 = Image.open(SRC / "P3_validation.png").convert("RGB")
ink = (np.asarray(p3).min(axis=2) < 200).any(axis=1)
top = np.where(ink)[0][0]
end = top
while ink[end]:
    end += 1
p3.crop((0, end + 6, p3.width, p3.height)).save(DST / "P3_validation.png")
