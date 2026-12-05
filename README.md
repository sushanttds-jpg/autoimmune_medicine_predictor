# 💊 Autoimmune Mortality by Gender

A small pandas exercise that looks at how deaths from autoimmune diseases split between women and men in the US.

> ⚠️ **Disclaimer:** This is an educational data science project. It is not medical advice and must not be used to make treatment decisions.

## What it does

The figures are typed into the scripts by hand: US recorded deaths 1999–2022 and estimated living patients, noted from CDC WONDER and published statistics. The exact CDC WONDER query wasn't saved, so the numbers are approximate and haven't been re-checked. Nothing is downloaded.

- **`all_fatal_autoimmune.py`**: groups deaths by disease and works out the female share of deaths.
- **`visualization.py`**: shows the female/male split of lupus (SLE) deaths.

## Result

```
             Disease  Total_Recorded_Deaths  Female_Deaths  Female_Mortality_Share_Pct
         Lupus (SLE)                  52430          44569                        85.0
Rheumatoid Arthritis                 133650         102450                        76.7
  Systemic Sclerosis                  28400          28400                         N/A
N/A = no male mortality figure in the dataset, so the female share can't be computed.
```

About **85% of recorded lupus deaths** in this data are women.

**Known gap:** Systemic Sclerosis shows N/A because the data has no male row for it yet. The script prints N/A rather than a misleading 100%.

![Terminal output of visualization.py](terminal_output.png)

## How to run

```bash
git clone https://github.com/sushanttds-jpg/autoimmune_medicine_predictor
cd autoimmune_medicine_predictor
pip install -r requirements.txt

python all_fatal_autoimmune.py   # mortality share by disease
python visualization.py          # lupus female/male split
```

Both scripts print a table to the terminal.

## Files

```
autoimmune_medicine_predictor/
├── all_fatal_autoimmune.py   # Female share of deaths per disease
├── visualization.py          # Lupus deaths split by gender
├── terminal_output.png       # Screenshot of visualization.py output
├── requirements.txt
└── README.md
```

## Next steps

- Add the male Systemic Sclerosis figures
- Turn the tables into charts with Matplotlib
- Export the deaths from a saved CDC WONDER query (underlying cause of death, ICD-10 M32 for lupus, M05–M06 for RA, M34 for systemic sclerosis) into a CSV and load that instead of hard-coding
- Try an actual prediction model, as the repo name promises

## Context

Built during my Bachelor of Data Science at the School of Mathematical Sciences, Tribhuvan University, to practise the basic data workflow.

**Sushant** · [@sushanttds-jpg](https://github.com/sushanttds-jpg)
