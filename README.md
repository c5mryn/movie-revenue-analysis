# movie-revenue-analysis
An end-to-end data analytics project exploring movie financial performance and predicting gross revenue using Power BI, statistical analysis, and linear regression.

# Beyond the Silver Screen
### An Analysis of the Movie Industry | 1980–2020

**Author:** Camryn Graham  
**Project Type:** Data Analytics & Business Intelligence  
**Tools:** Python, Microsoft Power BI, Statistical Analysis

## Project Overview

This project explores the financial performance of the movie industry by analyzing 7,668 movies released between 1980 and 2020. The primary objective is to determine whether production budget can serve as a reliable predictor of gross revenue and identify trends associated with financial success.

The project applies the Data Science Life Cycle, including data acquisition, preparation, exploratory analysis, predictive modeling, and evaluation.

## Research Question

Is there a formula for financial success in the movie industry?

## Dataset

- 7,668 movie records
- 15 variables
- Release years: 1980–2020
- Variables include production budget, gross revenue, genre, audience votes, movie scores, runtime, directors, and production companies.

## Tools & Technologies

- Python
- Microsoft Power BI
- Descriptive Statistics
- Pearson Correlation
- Linear Regression
- Data Visualization

## Methodology

1. **Data Acquisition:** Selected a historical movie industry dataset.
2. **Data Preparation:** Addressed missing values using mean imputation and categorical replacements while examining potential outliers.
3. **Exploratory Data Analysis:** Evaluated financial performance, genre distribution, and historical trends.
4. **Predictive Modeling:** Developed a linear regression model to estimate gross revenue based on production budget.
5. **Data Visualization:** Created a five-page interactive Power BI report to communicate findings.
6. **Model Evaluation:** Assessed statistical significance, predictive ability, and limitations.

## Key Findings

- Comedy was the most frequently represented genre.
- Animation and family movies demonstrated strong financial performance.
- Movies with larger production budgets generally generated higher gross revenue.
- Gross revenue increased over time at a faster rate than production budgets, without adjusting for inflation.
- A larger production budget does not guarantee financial success.

## Statistical Analysis

| Metric | Result |
|---|---:|
| Pearson Correlation | 0.7113 |
| R-squared | 0.5059 |
| P-value | < 0.0001 |
| Regression Slope | 3.3166 |

### Regression Equation

Predicted Gross Revenue = 3.3166 × Production Budget − 39,536,393.77

The model explains approximately 50.59% of the variation in gross revenue, indicating that production budget is a useful but incomplete predictor of movie revenue.

### Example Prediction

For a movie with a production budget of $100 million, the model predicts approximately $292.12 million in gross revenue.

## Power BI Report

The report consists of five pages:

1. Project Overview & Data Preparation
2. Financial Performance
3. Movie Performance
4. Regression Analysis & Revenue Prediction
5. Conclusion & Model Evaluation

## Limitations

- Missing financial values were replaced with their respective averages, potentially affecting statistical results.
- Financial values were not adjusted for inflation.
- Extreme financial values may have influenced the regression model.
- The dataset does not include movies released after 2020.
- Gross revenue alone does not establish profitability.

## Conclusion

Although production budget is strongly associated with gross revenue, financial success in the movie industry depends on multiple factors. The regression model provides a useful general estimation tool rather than a guaranteed prediction of financial performance.

## Skills Demonstrated

- Data cleaning and preprocessing
- Exploratory data analysis
- Business intelligence
- Statistical hypothesis testing
- Predictive modeling
- Interactive dashboard development
- Data storytelling
- Critical evaluation of analytical results

## Dashboard Preview

### Page 1: Project Overview & Data Preparation
![Project Overview](screenshots/01-project-overview.png)

### Page 2: Financial Performance
![Financial Performance](screenshots/02-financial-performance.png)

### Page 3: Movie Performance
![Movie Performance](screenshots/03-movie-performance.png)

### Page 4: Regression Analysis & Revenue Prediction
![Regression Analysis](screenshots/04-regression-analysis.png)

### Page 5: Conclusion & Model Evaluation
![Conclusion](screenshots/05-conclusion.png)



**GitHub:** https://github.com/c5mryn
