
#####################################################
# Jordan Beaird # Beaird@usf.edu                     #
# Date: November 2026                               #
#---------------------------------------------------#
# 01_data_cleaning.py: Cleans the 2025 CDC PLACES    #
# county dataset by selecting age-adjusted adult    #
# obesity and physical inactivity estimates for     #
# Florida's 67 counties.                            #
#####################################################

from pathlib import Path
import pandas as pd


def load_dataset(file_path: Path) -> pd.DataFrame:
    """
    Load the CDC PLACES CSV dataset.

    Args:
        file_path: Path to the original CDC dataset.

    Returns:
        The original dataset as a DataFrame.
    """
    return pd.read_csv(file_path, low_memory=False)


def clean_florida_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Filter and organize Florida obesity and physical
    inactivity estimates.

    Args:
        df: Original CDC PLACES dataset.

    Returns:
        Cleaned DataFrame with one row per Florida county.
    """

    # Filter the dataset to Florida.
    florida_df = df[df["StateAbbr"] == "FL"].copy()

    # Select adult obesity and physical inactivity.
    selected_df = florida_df[
        florida_df["MeasureId"].isin(["OBESITY", "LPA"])
    ].copy()

    # Keep age-adjusted prevalence estimates.
    selected_df = selected_df[
        selected_df["Data_Value_Type"] == "Age-adjusted prevalence"
    ].copy()

    # Select only the columns needed for analysis.
    selected_df = selected_df[
        ["LocationName", "MeasureId", "Data_Value"]
    ]

    # Organize the data into one row per county.
    cleaned_df = selected_df.pivot(
        index="LocationName",
        columns="MeasureId",
        values="Data_Value"
    ).reset_index()

    # Rename columns for easier interpretation.
    cleaned_df = cleaned_df.rename(columns={
        "LocationName": "County",
        "OBESITY": "Obesity_Percent",
        "LPA": "Physical_Inactivity_Percent"
    })

    # Sort counties alphabetically.
    cleaned_df = cleaned_df.sort_values("County")

    # Reset the row index.
    cleaned_df = cleaned_df.reset_index(drop=True)

    return cleaned_df


def main() -> None:
    """Clean and save the Florida county health dataset."""

    # Locate project folders.
    project_directory = Path(__file__).resolve().parent.parent
    data_path = project_directory / "data" / "florida_places_2025.csv"
    output_directory = project_directory / "outputs"

    # Create the outputs folder if necessary.
    output_directory.mkdir(parents=True, exist_ok=True)

    # Load original CDC dataset.
    df = load_dataset(data_path)

    # Clean Florida county data.
    cleaned_df = clean_florida_data(df)

    # Check the cleaned dataset.
    print("\n--- CLEANED FLORIDA DATASET ---")
    print(cleaned_df.to_string(index=False))

    print("\n--- DATASET SUMMARY ---")
    print(f"Number of counties: {len(cleaned_df)}")
    print(f"Number of columns: {len(cleaned_df.columns)}")

    # Check for missing values.
    print("\n--- MISSING VALUES ---")
    print(cleaned_df.isnull().sum())

    # Check for duplicate counties.
    print("\n--- DUPLICATE COUNTY CHECK ---")
    print(cleaned_df["County"].duplicated().sum())

    # Save cleaned dataset.
    output_path = output_directory / "florida_county_health_data.csv"
    cleaned_df.to_csv(output_path, index=False)

    print("\n--- FILE SAVED ---")
    print(output_path)


if __name__ == "__main__":
    main()

