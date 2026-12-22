# 💊 Autoimmune Mortality by Gender

[![CI](https://github.com/sushanttds-jpg/autoimmune_medicine_predictor/actions/workflows/ci.yml/badge.svg)](https://github.com/sushanttds-jpg/autoimmune_medicine_predictor/actions)

A small pandas exercise that looks at how deaths from autoimmune diseases split between women and men in the US.

> **About the name:** despite "medicine_predictor", nothing here predicts anything yet. It is a descriptive analysis; a model is on the to-do list below.

> ⚠️ **Disclaimer:** This is an educational data science project. It is not medical advice and must not be used to make treatment decisions.

## What it does

The figures are in [`deaths.csv`](deaths.csv): US recorded deaths 1999–2022 and estimated living patients, typed in by hand from CDC WONDER and published statistics. The exact CDC WONDER query wasn't saved, so every row's `Source` column says "not re-checked", and the numbers are approximate. Nothing is downloaded.

- **`all_fatal_autoimmune.py`**: groups deaths by disease and works out the female share of deaths.
- **`visualization.py`**: draws the female and male share of deaths as one bar per disease.

## Result

```
             Disease  Total_Recorded_Deaths  Female_Deaths  Female_Mortality_Share_Pct
         Lupus (SLE)                  52430          44569                        85.0
Rheumatoid Arthritis                 133650         102450                        76.7
  Systemic Sclerosis                  28400          28400                         N/A
N/A = no male mortality figure in the dataset, so the female share can't be computed.
```

![Female and male share of recorded deaths](deaths_by_gender.png)

About **85% of recorded lupus deaths** and **77% of RA deaths** in this data are women. That is a share of deaths, not a death rate: it says nothing about how likely a woman or a man with the disease is to die of it.

**Known gap:** Systemic Sclerosis shows N/A (and is left out of the chart) because the data has no male row for it yet. The script prints N/A rather than a misleading 100%.

## How to run

```bash
git clone https://github.com/sushanttds-jpg/autoimmune_medicine_predictor
cd autoimmune_medicine_predictor
pip install -r requirements.txt

python all_fatal_autoimmune.py   # mortality share by disease (prints a table)
python visualization.py          # saves deaths_by_gender.png
python -m unittest discover tests
```

## Files

```
autoimmune_medicine_predictor/
├── deaths.csv                # the hand-typed figures, with a Source column
├── all_fatal_autoimmune.py   # female share of deaths per disease
├── visualization.py          # chart of the female/male split
├── deaths_by_gender.png      # the chart
├── tests/                    # data checks and calculation tests
├── requirements.txt
└── README.md
```

## Next steps

- Add the male Systemic Sclerosis figures
- Add a death *rate* (deaths per living patient) next to the share, once the living counts are sourced
- Export the deaths from a saved CDC WONDER query (underlying cause of death, ICD-10 M32 for lupus, M05–M06 for RA, M34 for systemic sclerosis) and replace the hand-typed rows in `deaths.csv` with it
- Try an actual prediction model

## Context

Built during my Bachelor of Data Science at the School of Mathematical Sciences, Tribhuvan University, to practise the basic data workflow.

**Sushant** · [@sushanttds-jpg](https://github.com/sushanttds-jpg)
