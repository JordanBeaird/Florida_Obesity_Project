#####################################################
# Jordan Beaird # Beaird@usf.edu                     #
# Date: November 2026                               #
#---------------------------------------------------#
# 02_descriptive_statistics.py: Calculates summary   #
# statistics and identifies counties with the highest#
# and lowest obesity and physical inactivity rates. #
#####################################################

from pathlib import Path
import pandas as pd


def load_dataset(file_path: Path) -> pd.DataFrame:
    """
    Load the cleaned Florida county health dataset.

    Args:
        file_path: Path to the cleaned dataset.

    Returns:
        Cleaned county health data as a DataFrame.
    """
    return pd.read_csv(file_path)


def calculate_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate descriptive statistics for obesity and
    physical inactivity prevalence.

    Args:
        df: Cleaned Florida county health dataset.

    Returns:
        DataFrame containing descriptive statistics.
    """

    # Select numerical health variables.
    health_data = df[
        ["Physical_Inactivity_Percent", "Obesity_Percent"]
    ]

    # Calculate descriptive statistics.
    summary = health_data.describe().round(2)

    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(summary)

    # Calculate variance.
    print("\n--- VARIANCE ---")
    print(health_data.var().round(2))

    # Calculate range.
    print("\n--- RANGE ---")
    print((health_data.max() - health_data.min()).round(2))

    return summary


def identify_counties(df: pd.DataFrame) -> None:
    """
    Identify counties with the highest and lowest
    obesity and physical inactivity prevalence.

    Args:
        df: Cleaned Florida county health dataset.
    """

    # Identify counties with highest obesity prevalence.
    print("\n--- TOP 5 COUNTIES: OBESITY ---")
    print(df.nlargest(5, "Obesity_Percent").to_string(index=False))

    # Identify counties with lowest obesity prevalence.
    print("\n--- BOTTOM 5 COUNTIES: OBESITY ---")
    print(df.nsmallest(5, "Obesity_Percent").to_string(index=False))

    # Identify counties with highest physical inactivity.
    print("\n--- TOP 5 COUNTIES: PHYSICAL INACTIVITY ---")
    print(df.nlargest(
        5, "Physical_Inactivity_Percent"
    ).to_string(index=False))

    # Identify counties with lowest physical inactivity.
    print("\n--- BOTTOM 5 COUNTIES: PHYSICAL INACTIVITY ---")
    print(df.nsmallest(
        5, "Physical_Inactivity_Percent"
    ).to_string(index=False))


def main() -> None:
    """Calculate, display, and save descriptive statistics."""

    # Define project file paths.
    project_directory = Path(__file__).resolve().parent.parent
    input_file = (
        project_directory / "outputs" /
        "florida_county_health_data.csv"
    )
    output_file = (
        project_directory / "outputs" /
        "descriptive_statistics.csv"
    )

    # Load cleaned dataset.
    df = load_dataset(input_file)

    # Calculate descriptive statistics.
    summary = calculate_statistics(df)

    # Identify counties with extreme prevalence values.
    identify_counties(df)

    # Save descriptive statistics.
    summary.to_csv(output_file)

    print("\n--- FILE SAVED ---")
    print(output_file)


if __name__ == "__main__":
    main()

