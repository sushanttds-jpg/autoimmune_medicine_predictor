"""Chart of the female and male share of recorded deaths, using the same deaths.csv as the analysis."""

from pathlib import Path

import matplotlib.pyplot as plt

from all_fatal_autoimmune import load_deaths

OUT_FILE = Path(__file__).resolve().parent / "deaths_by_gender.png"


def death_shares(df):
    """Female and male share of recorded deaths for each disease that has both sexes."""
    wide = df.pivot_table(index="Disease", columns="Gender", values="Recorded_Deaths_US_1999_2022", aggfunc="sum")
    wide = wide.dropna()  # a share needs both sexes (Systemic Sclerosis has no male row yet)
    total = wide["Female"] + wide["Male"]
    return (wide.div(total, axis=0) * 100).round(1).sort_values("Female")


def main():
    shares = death_shares(load_deaths())
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.barh(shares.index, shares["Female"], color="#f47230")
    ax.barh(shares.index, shares["Male"], left=shares["Female"], color="#257de0")
    for i, (f, m) in enumerate(zip(shares["Female"], shares["Male"])):
        ax.text(f / 2, i, f"Women {f:.0f}%", ha="center", va="center", color="white", fontweight="bold")
        ax.text(f + m / 2, i, f"Men {m:.0f}%", ha="center", va="center", color="white", fontweight="bold")
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of recorded US deaths, 1999-2022 (%)")
    ax.set_title("Most recorded lupus and RA deaths in this data are women", loc="left", fontweight="bold")
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    fig.text(0.01, 0.01, "Hand-typed figures, not re-checked against CDC WONDER.", fontsize=8, color="#5b6470")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(OUT_FILE, dpi=150)
    print(shares.to_string())
    print(f"saved {OUT_FILE.name}")


if __name__ == "__main__":
    main()
