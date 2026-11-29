###################################################
# Jordan Beaird # Beaird@usf.edu                   #
# Date: November 2026                             #
#-------------------------------------------------#
# 03_correlation_analysis.py: Examines the         #
# relationship between obesity and physical        #
# inactivity using Pearson's correlation.          #
###################################################

import pandas as pd
from pathlib import Path
from scipy.stats import pearsonr


def main() -> None:
    """Calculate and save Pearson correlation results."""

    # Define project and file paths
    project_dir = Path(__file__).resolve().parent.parent
    input_file = project_dir / "outputs" / "florida_county_health_data.csv"

    # Load cleaned dataset
    df = pd.read_csv(input_file)

    # Define variables
    physical_inactivity = df["Physical_Inactivity_Percent"]
    obesity = df["Obesity_Percent"]

    # Calculate Pearson correlation
    r, p_value = pearsonr(physical_inactivity, obesity)

    print("\n--- PEARSON CORRELATION ANALYSIS ---")
    print(f"Number of counties: {len(df)}")
    print(f"Correlation coefficient (r): {r:.4f}")
    print(f"P-value: {p_value:.6e}")

    # Correlation matrix
    print("\n--- CORRELATION MATRIX ---")
    correlation_matrix = df[
        ["Physical_Inactivity_Percent", "Obesity_Percent"]
    ].corr()

    print(correlation_matrix.round(4))

    # Test statistical significance
    alpha = 0.05

    print("\n--- HYPOTHESIS TEST ---")

    if p_value < alpha:
        print("Reject the null hypothesis.")
        print("The correlation is statistically significant.")
    else:
        print("Fail to reject the null hypothesis.")
        print("The correlation is not statistically significant.")

    # Save correlation results
    results = pd.DataFrame({
        "Number_of_Counties": [len(df)],
        "Pearson_r": [r],
        "P_Value": [p_value]
    })

    output_file = project_dir / "outputs" / "correlation_results.csv"
    results.to_csv(output_file, index=False)

    print("\n--- FILE SAVED ---")
    print(output_file)


if __name__ == "__main__":
    main()
