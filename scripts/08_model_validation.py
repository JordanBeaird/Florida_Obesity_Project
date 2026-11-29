###################################################
# Jordan Beaird # Beaird@usf.edu                   #
# Date: November 2026                             #
#-------------------------------------------------#
# 08_model_validation.py: Evaluates regression    #
# assumptions by testing residual normality,      #
# variance, and spatial autocorrelation.          #
###################################################

import geopandas as gpd
import pandas as pd
import statsmodels.api as sm
import numpy as np
from pathlib import Path
from libpysal.weights import Queen
from esda.moran import Moran
from statsmodels.stats.diagnostic import het_breuschpagan
from scipy.stats import shapiro

# Define file paths
project_dir = Path(__file__).resolve().parent.parent
output_dir = project_dir / "outputs"

# Load geographic dataset
florida = gpd.read_file(
    output_dir / "florida_health_geographic.geojson"
)

# Fit linear regression model
X = sm.add_constant(
    florida["Physical_Inactivity_Percent"]
)

y = florida["Obesity_Percent"]

model = sm.OLS(y, X).fit()

# Obtain regression residuals
residuals = model.resid

# Create spatial weights
weights = Queen.from_dataframe(
    florida,
    use_index=False
)

weights.transform = "R"

# Set random seed
np.random.seed(42)

# Test residual spatial autocorrelation
moran = Moran(
    residuals.values,
    weights,
    permutations=9999
)

print("\n--- RESIDUAL SPATIAL AUTOCORRELATION ---")
print(f"Moran's I: {moran.I:.4f}")
print(f"P-value: {moran.p_sim:.4f}")

# Test residual normality
shapiro_stat, shapiro_p = shapiro(residuals)

print("\n--- SHAPIRO-WILK NORMALITY TEST ---")
print(f"Statistic: {shapiro_stat:.4f}")
print(f"P-value: {shapiro_p:.4f}")

# Test constant residual variance
bp_test = het_breuschpagan(
    residuals,
    model.model.exog
)

print("\n--- BREUSCH-PAGAN TEST ---")
print(f"LM statistic: {bp_test[0]:.4f}")
print(f"P-value: {bp_test[1]:.4f}")

# Save validation results
results = pd.DataFrame({
    "Test": [
        "Residual Moran's I",
        "Shapiro-Wilk",
        "Breusch-Pagan"
    ],
    "Statistic": [
        moran.I,
        shapiro_stat,
        bp_test[0]
    ],
    "P_Value": [
        moran.p_sim,
        shapiro_p,
        bp_test[1]
    ]
})

results.to_csv(
    output_dir / "model_validation_results.csv",
    index=False
)

print("\n--- FILE SAVED ---")
print("model_validation_results.csv")