"""
Movie Revenue Regression Analysis
Author: Camryn Graham

Objective:
Analyze the relationship between movie production budgets
and gross revenue using simple linear regression.

Tools: Python, Pandas, SciPy
"""

import pandas as pd
from scipy import stats

# Load cleaned dataset
df = pd.read_excel("movie_cleaned.xlsx")

# Independent and dependent variables
x = df["budget"]
y = df["gross"]

# Perform linear regression
slope, intercept, r, p, std_err = stats.linregress(x, y)

# Calculate R-squared
r_squared = r ** 2

# Display regression statistics
print("MOVIE REVENUE REGRESSION ANALYSIS")
print("---------------------------------")
print(f"Pearson's r: {r:.4f}")
print(f"P-value: {p:.4e}")
print(f"Slope: {slope:.4f}")
print(f"R-squared: {r_squared:.4f}")
print(f"Y-intercept: {intercept:,.2f}")

# Display regression equation
print(f"\nRegression Equation: y = {slope:.4f}x {intercept:+.2f}")

# Predict revenue for a $100 million production budget
budget = 100000000
prediction = slope * budget + intercept

# Display prediction results
print("\nREVENUE PREDICTION")
print("---------------------------------")
print(f"Production Budget: ${budget:,.2f}")
print(f"Predicted Revenue: ${prediction:,.2f}")
