"""
Female share of recorded US deaths for a few autoimmune diseases.

The figures below are typed in by hand (US deaths 1999-2022, noted from CDC WONDER
and published statistics). The exact query was not recorded, so treat them as
approximate until they are re-checked against a saved CDC WONDER export.
"""


import pandas as pd


def run_mortality_analysis():
    # Hand-typed figures (see module docstring)
    data = {
        'Disease': ['Lupus (SLE)', 'Lupus (SLE)', 'Rheumatoid Arthritis', 'Rheumatoid Arthritis', 'Systemic Sclerosis'],
        'Gender': ['Female', 'Male', 'Female', 'Male', 'Female'],
        'High_Risk_Age_Onset': ['15-44', '15-44', '30-60', '30-60', '30-50'],
        'Recorded_Deaths_US_1999_2022': [44569, 7861, 102450, 31200, 28400],
        'Estimated_Living_US': [1350000, 150000, 1100000, 350000, 75000]
    }
    df = pd.DataFrame(data)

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
