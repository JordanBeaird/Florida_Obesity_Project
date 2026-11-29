###################################################
# Jordan Beaird # Beaird@usf.edu                   #
# Date: November 2026                             #
#-------------------------------------------------#
# 06_geographic_mapping.py: Merges health data     #
# with county boundaries and creates maps of      #
# obesity and physical inactivity prevalence.     #
###################################################

import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from pathlib import Path


def main() -> None:
    """Merge geographic and health data and create county maps."""

    # Define file paths
    project_dir = Path(__file__).resolve().parent.parent
    data_dir = project_dir / "data"
    output_dir = project_dir / "outputs"

    # Load cleaned health data
    health_df = pd.read_csv(
        output_dir / "florida_county_health_data.csv"
    )

    # Load US county boundaries
    counties = gpd.read_file(
        data_dir / "cb_2025_us_county_500k.zip"
    )

    # Filter for Florida counties
    florida = counties[counties["STATEFP"] == "12"].copy()

    print("\n--- GEOGRAPHIC DATA ---")
    print(f"Florida counties: {len(florida)}")

    # Merge geographic boundaries with health data
    florida_health = florida.merge(
        health_df,
        left_on="NAME",
        right_on="County",
        how="left",
        validate="one_to_one"
    )

    # Validate merged dataset
    print("\n--- MERGED DATASET ---")
    print(f"Total counties: {len(florida_health)}")

    print("\n--- MISSING HEALTH DATA ---")
    print(
        florida_health[
            ["Obesity_Percent", "Physical_Inactivity_Percent"]
        ].isna().sum()
    )

    # Stop if geographic data did not merge correctly
    if len(florida_health) != 67:
        raise ValueError("Expected 67 Florida counties.")

    if florida_health[
        ["Obesity_Percent", "Physical_Inactivity_Percent"]
    ].isna().any().any():
        raise ValueError("Some counties have missing health data.")

    # Convert to projected coordinate system
    florida_health = florida_health.to_crs(epsg=5070)

    # Create obesity choropleth map
    fig, ax = plt.subplots(figsize=(10, 9))

    florida_health.plot(
        column="Obesity_Percent",
        cmap="OrRd",
        linewidth=0.5,
        edgecolor="gray",
        legend=True,
        vmin=15,
        vmax=45,
        legend_kwds={
            "label": "Adult Obesity Prevalence (%)",
            "orientation": "horizontal",
            "shrink": 0.7
        },
        ax=ax
    )

    ax.set_title(
        "Adult Obesity Prevalence Across Florida Counties",
        fontsize=16
    )

    ax.set_axis_off()

    fig.text(
        0.5, 0.03,
        "Source: CDC PLACES 2025; U.S. Census Bureau",
        ha="center",
        fontsize=9
    )

    plt.savefig(
        output_dir / "florida_obesity_map.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # Create physical inactivity choropleth map
    fig, ax = plt.subplots(figsize=(10, 9))

    florida_health.plot(
        column="Physical_Inactivity_Percent",
        cmap="OrRd",
        linewidth=0.5,
        edgecolor="gray",
        legend=True,
        vmin=15,
        vmax=45,
        legend_kwds={
            "label": "Adult Physical Inactivity Prevalence (%)",
            "orientation": "horizontal",
            "shrink": 0.7
        },
        ax=ax
    )

    ax.set_title(
        "Adult Physical Inactivity Across Florida Counties",
        fontsize=16
    )

    ax.set_axis_off()

    fig.text(
        0.5, 0.03,
        "Source: CDC PLACES 2025; U.S. Census Bureau",
        ha="center",
        fontsize=9
    )

    plt.savefig(
        output_dir / "florida_inactivity_map.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # Save merged geographic dataset
    florida_health.to_file(
        output_dir / "florida_health_geographic.geojson",
        driver="GeoJSON"
    )

    print("\n--- GEOGRAPHIC FILES SAVED ---")
    print("florida_obesity_map.png")
    print("florida_inactivity_map.png")
    print("florida_health_geographic.geojson")


if __name__ == "__main__":
    main()
