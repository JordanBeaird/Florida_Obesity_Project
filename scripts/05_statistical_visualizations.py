###################################################
# Jordan Beaird # Beaird@usf.edu                   #
# Date: November 2026                             #
#-------------------------------------------------#
# 05_statistical_visualizations.py: Creates       #
# histograms, a boxplot, and a residual plot for   #
# obesity and physical inactivity analysis.       #
###################################################

import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.api as sm
from pathlib import Path


def main() -> None:
    """Create and save statistical visualizations."""

    # Define file paths
    project_dir = Path(__file__).resolve().parent.parent
    output_dir = project_dir / "outputs"

    # Load cleaned dataset
    df = pd.read_csv(
        output_dir / "florida_county_health_data.csv"
    )

    # Obesity histogram
    plt.figure(figsize=(8, 5))
    plt.hist(
        df["Obesity_Percent"],
        bins=10,
        color="steelblue",
        edgecolor="black"
    )
    plt.axvline(
        df["Obesity_Percent"].mean(),
        color="darkred",
        linestyle="--",
        label="Mean"
    )
    plt.xlabel("Adult Obesity Prevalence (%)")
    plt.ylabel("Number of Counties")
    plt.title("Distribution of Obesity Across Florida Counties")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_dir / "obesity_histogram.png", dpi=300)
    plt.close()

    # Physical inactivity histogram
    plt.figure(figsize=(8, 5))
    plt.hist(
        df["Physical_Inactivity_Percent"],
        bins=10,
        color="seagreen",
        edgecolor="black"
    )
    plt.axvline(
        df["Physical_Inactivity_Percent"].mean(),
        color="darkred",
        linestyle="--",
        label="Mean"
    )
    plt.xlabel("Adult Physical Inactivity Prevalence (%)")
    plt.ylabel("Number of Counties")
    plt.title("Distribution of Physical Inactivity Across Florida Counties")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_dir / "inactivity_histogram.png", dpi=300)
    plt.close()

    # Comparative boxplot
    plt.figure(figsize=(8, 6))
    plt.boxplot(
        [
            df["Physical_Inactivity_Percent"],
            df["Obesity_Percent"]
        ],
        tick_labels=["Physical Inactivity", "Obesity"],
        patch_artist=True,
        boxprops=dict(facecolor="lightblue")
    )
    plt.ylabel("Prevalence (%)")
    plt.title("Comparison of County-Level Health Measures")
    plt.grid(axis="y", alpha=0.2)
    plt.tight_layout()
    plt.savefig(output_dir / "health_boxplot.png", dpi=300)
    plt.close()

    # Fit regression model
    X = sm.add_constant(df["Physical_Inactivity_Percent"])
    y = df["Obesity_Percent"]
    model = sm.OLS(y, X).fit()

    # Residual plot
    plt.figure(figsize=(8, 5))
    plt.scatter(
        model.fittedvalues,
        model.resid,
        color="steelblue",
        alpha=0.75
    )
    plt.axhline(0, color="darkred", linestyle="--")
    plt.xlabel("Predicted Obesity Prevalence (%)")
    plt.ylabel("Residuals (Percentage Points)")
    plt.title("Linear Regression Residual Plot")
    plt.tight_layout()
    plt.savefig(output_dir / "residual_plot.png", dpi=300)
    plt.close()

    print("\n--- VISUALIZATIONS SAVED ---")
    print("obesity_histogram.png")
    print("inactivity_histogram.png")
    print("health_boxplot.png")
    print("residual_plot.png")


if __name__ == "__main__":
    main()
