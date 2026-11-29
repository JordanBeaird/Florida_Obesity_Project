###################################################
# Jordan Beaird # Beaird@usf.edu                   #
# Date: November 2026                             #
#-------------------------------------------------#
# 04_linear_regression.py: Uses linear regression #
# to examine the relationship between physical    #
# inactivity and obesity across Florida counties.  #
###################################################

import pandas as pd
import statsmodels.api as sm
from pathlib import Path
import matplotlib.pyplot as plt


def main() -> None:
    """Perform linear regression and create a scatterplot."""

    # Define file paths
    project_dir = Path(__file__).resolve().parent.parent
    input_file = project_dir / "outputs" / "florida_county_health_data.csv"

    # Load cleaned dataset
    df = pd.read_csv(input_file)

    # Define independent and dependent variables
    X = df["Physical_Inactivity_Percent"]
    y = df["Obesity_Percent"]

    # Add intercept
    X_model = sm.add_constant(X)

    # Fit ordinary least squares regression model
    model = sm.OLS(y, X_model).fit()

    # Display regression results
    print("\n--- LINEAR REGRESSION RESULTS ---")
    print(model.summary())

    # Display key findings
    print("\n--- KEY REGRESSION FINDINGS ---")
    print(f"Intercept: {model.params['const']:.4f}")
    print(f"Slope: {model.params['Physical_Inactivity_Percent']:.4f}")
    print(f"R-squared: {model.rsquared:.4f}")
    print(f"Adjusted R-squared: {model.rsquared_adj:.4f}")
    print(f"P-value: {model.pvalues['Physical_Inactivity_Percent']:.6e}")

    # Save regression summary
    summary_file = project_dir / "outputs" / "regression_results.txt"
    summary_file.write_text(model.summary().as_text())

    # Create scatterplot
    plt.figure(figsize=(9, 6))

    plt.scatter(
        X,
        y,
        color="steelblue",
        alpha=0.75,
        label="Florida counties"
    )

    # Add regression line
    x_sorted = X.sort_values()
    predicted = model.predict(sm.add_constant(x_sorted))

    plt.plot(
        x_sorted,
        predicted,
        color="darkred",
        linewidth=2,
        label="Regression line"
    )

    # Add labels and title
    plt.xlabel("Adult Physical Inactivity Prevalence (%)")
    plt.ylabel("Adult Obesity Prevalence (%)")
    plt.title("Physical Inactivity and Obesity Across Florida Counties")

    # Add statistical annotation
    plt.text(
        0.05,
        0.95,
        f"R² = {model.rsquared:.3f}\nn = {len(df)}",
        transform=plt.gca().transAxes,
        verticalalignment="top"
    )

    plt.legend()
    plt.grid(alpha=0.2)
    plt.tight_layout()

    # Save visualization
    plot_file = project_dir / "outputs" / "regression_scatterplot.png"
    plt.savefig(plot_file, dpi=300, bbox_inches="tight")

    print("\n--- FILES SAVED ---")
    print(summary_file)
    print(plot_file)

    plt.show()


if __name__ == "__main__":
    main()
