import math
import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import all_fatal_autoimmune as analysis
import visualization


def two_sexes():
    return pd.DataFrame({
        "Disease": ["X", "X", "Y"],
        "Gender": ["Female", "Male", "Female"],
        "High_Risk_Age_Onset": ["15-44"] * 3,
        "Recorded_Deaths_US_1999_2022": [75, 25, 40],
        "Estimated_Living_US": [100, 100, 100],
    })


class TestDataFile(unittest.TestCase):
    def setUp(self):
        self.df = analysis.load_deaths()

    def test_columns_and_no_missing_values(self):
        self.assertIn("Source", self.df.columns)
        self.assertFalse(self.df.isna().any().any())

    def test_one_row_per_disease_and_gender(self):
        self.assertFalse(self.df.duplicated(["Disease", "Gender"]).any())

    def test_every_row_admits_it_is_unverified(self):
        self.assertTrue(self.df["Source"].str.contains("not re-checked").all())

    def test_counts_are_positive(self):
        self.assertTrue((self.df["Recorded_Deaths_US_1999_2022"] > 0).all())
        self.assertTrue((self.df["Estimated_Living_US"] > 0).all())


class TestFemaleShare(unittest.TestCase):
    def test_share_when_both_sexes_are_present(self):
        out = analysis.female_share_by_disease(two_sexes()).set_index("Disease")
        self.assertEqual(out.loc["X", "Female_Mortality_Share_Pct"], 75.0)
        self.assertEqual(out.loc["X", "Total_Recorded_Deaths"], 100)

    def test_one_sex_only_gives_nan_not_a_fake_100(self):
        out = analysis.female_share_by_disease(two_sexes()).set_index("Disease")
        self.assertTrue(math.isnan(out.loc["Y", "Female_Mortality_Share_Pct"]))

    def test_real_data_values(self):
        out = analysis.female_share_by_disease(analysis.load_deaths()).set_index("Disease")
        self.assertEqual(out.loc["Lupus (SLE)", "Female_Mortality_Share_Pct"], 85.0)
        self.assertEqual(out.loc["Rheumatoid Arthritis", "Female_Mortality_Share_Pct"], 76.7)


class TestDeathShares(unittest.TestCase):
    def test_shares_add_to_100_and_skip_one_sex_diseases(self):
        out = visualization.death_shares(two_sexes())
        self.assertEqual(list(out.index), ["X"])
        self.assertEqual(out.loc["X", "Female"] + out.loc["X", "Male"], 100.0)

    def test_real_data_lists_lupus_and_ra(self):
        out = visualization.death_shares(analysis.load_deaths())
        self.assertEqual(set(out.index), {"Lupus (SLE)", "Rheumatoid Arthritis"})


if __name__ == "__main__":
    unittest.main()
