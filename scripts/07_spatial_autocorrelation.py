###################################################
# Jordan Beaird # Beaird@usf.edu                   #
# Date: November 2026                             #
#-------------------------------------------------#
# 07_spatial_autocorrelation.py: Calculates       #
# Global Moran's I to examine geographic          #
# clustering of obesity and physical inactivity.  #
###################################################

import pandas as pd
import geopandas as gpd
import numpy as np
from pathlib import Path
from libpysal.weights import Queen, KNN
from esda.moran import Moran
import matplotlib.pyplot as plt


def main() -> None:
    """Calculate spatial autocorrelation and create Moran scatterplots."""

    # Define file paths
    project_dir = Path(__file__).resolve().parent.parent
    output_dir = project_dir / "outputs"

    # Load geographic health dataset
    florida = gpd.read_file(
        output_dir / "florida_health_geographic.geojson"
    )

    florida = florida.to_crs(epsg=5070)

    # Create Queen contiguity spatial weights
    weights = Queen.from_dataframe(
        florida,
        use_index=False
    )

    # Check for counties without neighbors
    print("\n--- SPATIAL WEIGHTS ---")
    print(f"Number of counties: {weights.n}")
    print(f"Counties without neighbors: {weights.islands}")

    # Use nearest neighbors if any counties are isolated
    if weights.islands:
        print("Using four nearest neighbors instead.")
        weights = KNN.from_dataframe(florida, k=4)

    # Row-standardize spatial weights
    weights.transform = "R"

    # Ensure reproducible permutation results
    np.random.seed(42)

    # Define health measures
    variables = {
        "Obesity": "Obesity_Percent",
        "Physical Inactivity": "Physical_Inactivity_Percent"
    }

    results = []

    # Calculate Global Moran's I
    for name, column in variables.items():

        moran = Moran(
            florida[column].values,
            weights,
            permutations=9999
        )

        print(f"\n--- MORAN'S I: {name.upper()} ---")
        print(f"Moran's I: {moran.I:.4f}")
        print(f"Expected I: {moran.EI:.4f}")
        print(f"Permutation p-value: {moran.p_sim:.4f}")
        print(f"Z-score: {moran.z_sim:.4f}")

        # Interpret statistical significance
        if moran.p_sim < 0.05:
            if moran.I > moran.EI:
                print("Significant positive spatial autocorrelation.")
            else:
                print("Significant negative spatial autocorrelation.")
        else:
            print("No statistically significant spatial autocorrelation.")

        results.append({
            "Health_Measure": name,
            "Morans_I": moran.I,
            "Expected_I": moran.EI,
            "P_Value": moran.p_sim,
            "Z_Score": moran.z_sim
        })

        # Create Moran scatterplot
        standardized = moran.z

        spatial_lag = weights.sparse @ standardized

        plt.figure(figsize=(8, 6))

        plt.scatter(
            standardized,
            spatial_lag,
            color="steelblue",
            alpha=0.75
        )

        plt.axhline(0, color="gray", linestyle="--")
        plt.axvline(0, color="gray", linestyle="--")

        # Add Moran's I slope line
        x_line = np.linspace(
            standardized.min(),
            standardized.max(),
            100
        )

        plt.plot(
            x_line,
            moran.I * x_line,
            color="darkred",
            linewidth=2
        )

        plt.xlabel(f"Standardized {name} Prevalence")
        plt.ylabel("Spatial Lag (Neighboring Counties)")
        plt.title(f"Moran's I Scatterplot: {name}")

        plt.text(
            0.05,
            0.95,
            f"Moran's I = {moran.I:.3f}\np = {moran.p_sim:.4f}",
            transform=plt.gca().transAxes,
            verticalalignment="top"
        )

        plt.tight_layout()

        # Save scatterplot
        filename = name.lower().replace(" ", "_")

        plt.savefig(
            output_dir / f"morans_{filename}.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

    # Save statistical results
    results_df = pd.DataFrame(results)

    results_df.to_csv(
        output_dir / "spatial_autocorrelation_results.csv",
        index=False
    )


if __name__ == "__main__":
    main()
