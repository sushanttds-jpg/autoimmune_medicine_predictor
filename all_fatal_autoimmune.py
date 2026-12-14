"""
Female share of recorded US deaths for a few autoimmune diseases.

The figures are in deaths.csv. They were typed in by hand (US deaths 1999-2022, noted from CDC WONDER
and published statistics). The exact query was not recorded, so treat them as
approximate until they are re-checked against a saved CDC WONDER export.
"""

from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).resolve().parent / "deaths.csv"


def load_deaths(path=DATA_FILE):
    return pd.read_csv(path)


def run_mortality_analysis(df=None):
    if df is None:
        df = load_deaths()

    # Compute female mortality share by disease
    results = []
    for disease, group in df.groupby('Disease'):
        total_deaths = group['Recorded_Deaths_US_1999_2022'].sum()
        female_deaths = group.loc[group['Gender'] == 'Female', 'Recorded_Deaths_US_1999_2022'].sum()
        # A share needs both sexes; with only one row the "share" would be a fake 100%.
        has_both = set(group['Gender']) >= {'Female', 'Male'}
        if has_both and total_deaths > 0:
            female_share = round((female_deaths / total_deaths) * 100, 1)
        else:
            female_share = float('nan')
        results.append({
            'Disease': disease,
            'Total_Recorded_Deaths': total_deaths,
            'Female_Deaths': female_deaths,
            'Female_Mortality_Share_Pct': female_share
        })

    summary_df = pd.DataFrame(results)
    print("\n--- AUTOIMMUNE MORTALITY & GENDER DISPARITY SUMMARY ---")
    print(summary_df.to_string(index=False, na_rep='N/A'))
    print("N/A = no male mortality figure in the dataset, so the female share can't be computed.")
    return summary_df


if __name__ == '__main__':
    run_mortality_analysis()
