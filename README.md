# Geographic Patterns of Obesity and Physical Inactivity Among Adults in Florida

**Author:** Jordan Beaird  
**University:** University of South Florida  
**Course:** HSC 4933 – Python for Health Analytics  
**Semester:** Fall 2026

## Project Overview

This project examines geographic patterns of adult obesity and physical inactivity across Florida's 67 counties using statistical analysis, geographic mapping, and spatial autocorrelation.

## Research Questions

1. Which Florida counties have the highest and lowest adult obesity prevalence?
2. Do counties with higher physical inactivity prevalence also have higher obesity prevalence?
3. Are counties with similar obesity prevalence geographically clustered?

## Data Sources

- [CDC PLACES 2025 County-Level Dataset](https://data.cdc.gov/d/swc5-untb)
- [U.S. Census Bureau 2025 Cartographic Boundary Files](https://www.census.gov/geographies/mapping-files/2025/geo/carto-boundary-file.html)

The study uses age-adjusted adult obesity and leisure-time physical inactivity prevalence estimates for all 67 Florida counties.

## Repository Structure

- `data/` — Original health and geographic datasets.
- `scripts/` — Python scripts used for data cleaning and analysis.
- `outputs/` — Cleaned datasets, statistical results, graphs, and maps.
- `requirements.txt` — Required Python packages and versions.
- `LICENSE` — Project licensing information.

## Installation

This project was developed using Python 3.13 and PyCharm.

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
```
## License

This project's code is licensed under the MIT License.
See the LICENSE file for details. Original datasets
remain subject to their respective source terms.
## Running the Analysis

Run the following scripts in numerical order from the project root directory:
| Script | Purpose |
|---|---|
| 01_data_cleaning.py | Filters and cleans CDC PLACES data. |
| 02_descriptive_statistics.py | Calculates summary statistics. |
| 03_correlation_analysis.py | Calculates Pearson's correlation coefficient. |
| 04_linear_regression.py | Models the relationship between physical inactivity and obesity. |
| 05_statistical_visualizations.py | Generates statistical graphs. |
| 06_geographic_mapping.py | Creates county-level geographic maps. |
| 07_spatial_autocorrelation.py | Calculates Global Moran's I. |
| 08_model_validation.py | Evaluates regression assumptions. |

## Submission

This repository is submitted as the final project for HSC 4933 – Python for Health Analytics at the University of South Florida. All analytical scripts, datasets, and generated results are included.

```bash
python scripts/01_data_cleaning.py
python scripts/02_descriptive_statistics.py
python scripts/03_correlation_analysis.py
python scripts/04_linear_regression.py
python scripts/05_statistical_visualizations.py
python scripts/06_geographic_mapping.py
python scripts/07_spatial_autocorrelation.py
python scripts/08_model_validation.py
```

All generated results are saved in the `outputs/` directory.

## Key Findings

- Gadsden County had the highest obesity prevalence (44.5%), while Monroe County had the lowest (25.5%).
- Physical inactivity and obesity demonstrated a strong positive correlation (r = 0.724).
- Linear regression accounted for 52.5% of observed county-level variation in obesity prevalence.
- Obesity demonstrated significant geographic clustering (Moran's I = 0.2840, p = 0.0006).
- Regression diagnostics identified heteroscedasticity and residual spatial autocorrelation.

## Limitations

The cross sectional, county-level study design cannot establish causality or individual level relationships. Additional socioeconomic and environmental factors were not examined. Regression assumption violations also limit conventional statistical inference.


## License

See the `LICENSE` file for licensing information.

## Acknowledgments

This project was completed as part of HSC 4933 at the University of South Florida. Data were provided by the CDC and U.S. Census Bureau.

