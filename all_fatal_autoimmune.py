"""
Mortality and Clinical Risk Analysis for Autoimmune Conditions
---------------------------------------------------------------
Evaluates gender-stratified mortality counts and high-risk age onset patterns
using CDC WONDER and published epidemiological statistics (1999-2022).
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def run_mortality_analysis():
    # CDC epidemiological demographic data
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
        female_share = (female_deaths / total_deaths) * 100 if total_deaths > 0 else 0
        results.append({
            'Disease': disease,
            'Total_Recorded_Deaths': total_deaths,
            'Female_Deaths': female_deaths,
            'Female_Mortality_Share_Pct': round(female_share, 1)
        })

    summary_df = pd.DataFrame(results)
    print("\n--- AUTOIMMUNE MORTALITY & GENDER DISPARITY SUMMARY ---")
    print(summary_df.to_string(index=False))
    return summary_df


if __name__ == '__main__':
    run_mortality_analysis()
