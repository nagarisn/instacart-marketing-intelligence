# Instacart Marketing Intelligence

### Understanding Grocery Shopping Behavior & Driving Data-Informed Marketing Decisions

## Author Information

| | |
|---|---|
| **Author** | Sethu Kruthin |
| **Faculty Instructor** | Prof. Shivani Shukla |
| **University** | University of San Francisco |
| **Program** | Master of Science in Marketing Intelligence |
| **Course** | Applied Statistics in Marketing |
| **Semester** | Fall 2026 |
| **Project** | Final Project — How America Shops for Groceries |

## Project Overview

This project analyzes historical Instacart grocery transactions to understand
customer shopping habits, purchasing frequency, product loyalty, basket
associations, and opportunities for personalized marketing.

The objective is to translate large-scale transactional data into actionable
marketing decisions that improve customer engagement, repeat purchases, and
cross-selling opportunities while considering statistical uncertainty and
campaign profitability.

## Business Problem

Customers exhibit different shopping frequencies, product preferences,
basket sizes, and repeat-purchase behaviors.

Applying a uniform marketing strategy across all customers may overlook
these differences and result in inefficient customer targeting.

This project explores how Instacart can leverage historical transactional
data to develop behavior-based marketing strategies, personalized
recommendations, and economically viable campaigns.

## Dataset

The analysis uses the historical Instacart grocery shopping dataset.

| Dataset Characteristic | Count |
|---|---:|
| Customers | 206,209 |
| Total Orders | 3,421,083 |
| Historical Prior Orders | 3,214,874 |
| Prior Product-Order Records | 32,434,489 |
| Products in Catalog | 49,688 |
| Aisles | 134 |
| Departments | 21 |

Raw datasets are excluded from this repository.

## Research Questions

1. When and how frequently do customers shop?
2. How do shopping habits change as customers gain experience?
3. Which departments and products demonstrate strong repeat-purchase behavior?
4. Does product position within a shopping cart relate to reorder behavior?
5. Which products are frequently purchased together?
6. How can Instacart segment customers using behavioral characteristics?
7. Which factors are associated with basket size?
8. How can historical shopping behavior inform a profitable personalized campaign?

## Analytical Methodology

- Data quality and relational integrity validation
- Descriptive statistics and frequency distributions
- Customer-level behavioral analysis
- Paired differences and 95% confidence intervals
- Product, aisle, and department reorder analysis
- Market basket analysis: support, confidence, and lift
- Behavioral customer segmentation
- Multiple linear regression
- Held-out historical campaign baseline estimation
- Campaign profitability and sensitivity analysis
- Randomized A/B testing design
- Statistical power and sample size analysis

## Key Findings

### Shopping Habits

- The median historical shopping interval is seven days.
- More than half of customers have an average recorded shopping interval
  exceeding fourteen days.
- Among 50,731 eligible customers, later shopping intervals were
  approximately 0.77 days shorter than earlier intervals,
  with a 95% confidence interval of -0.82 to -0.72 days.

### Product Loyalty

- Approximately 58.97% of historical product-order records represent
  repeat purchases.
- Produce, dairy and eggs, and beverages demonstrate strong
  repeat-purchase behavior.
- Product-level reorder rates and total reorder contributions provide
  different perspectives on purchasing behavior.

### Shopping Cart Behavior

- The overall first-position product reorder rate was approximately 67.81%.
- The overall last-position product reorder rate was approximately 46.48%.
- The average customer-level difference was approximately 22.96
  percentage points.
- These findings suggest an association between cart position and
  repeat-purchase behavior, rather than a causal relationship.

### Market Basket Analysis

- Market basket analysis identified cross-selling opportunities using
  product co-occurrence, support, confidence, and lift.
- Recommendation opportunities were evaluated using both association
  strength and the number of eligible shopping baskets.

### Customer Segmentation

Customers were classified into five behavioral segments:

1. Limited History
2. Frequent Shoppers — Large Baskets
3. Frequent Shoppers — Small Baskets
4. Less Frequent Shoppers — Large Baskets
5. Less Frequent Shoppers — Small Baskets

These segments provide a framework for differentiated marketing strategies.

### Multiple Regression

The multiple regression model explained approximately 1.18% of the
variation in basket size.

Although several variables demonstrated statistically significant
associations, the low explanatory power indicates that the selected
variables alone are insufficient for accurate basket-size prediction.

### Campaign Economics

The proposed cross-selling campaign requires approximately 2.64
percentage points of incremental conversion lift to break even under
the assumed costs.

At a target lift of three percentage points, the illustrative campaign
generates a projected ROI of approximately 13.52%.

These projections are based on hypothetical costs, contribution margins,
and campaign reach rather than observed financial outcomes.

## Strategic Marketing Recommendations

### 1. Personalized Replenishment Reminders

Align customer communications with individual historical shopping intervals
rather than applying the same communication frequency to every customer.

### 2. Personalized Product Recommendations

Prioritize previously purchased products in relevant shopping suggestions
and reorder experiences.

### 3. Contextual Cross-Selling

Use market basket associations to identify potentially relevant complementary
products and evaluate their incremental impact through experimentation.

### 4. Behavioral Customer Targeting

Develop differentiated marketing strategies based on shopping frequency,
basket size, purchase history, and behavioral consistency.

### 5. Profitability-Driven Campaign Decisions

Evaluate campaign profitability alongside statistical significance.
Validate incremental effects before implementing campaigns at scale.

## Campaign Experiment

A proposed randomized A/B test evaluates whether contextual product
recommendations improve conversion relative to an untreated control group.

| Experimental Parameter | Value |
|---|---:|
| Historical Held-Out Baseline Conversion | 10.22% |
| Minimum Detectable Absolute Lift | 3 Percentage Points |
| Target Conversion Rate | 13.22% |
| Significance Level | 5% |
| Statistical Power | 80% |
| Required Customers per Group | 1,804 |
| Total Required Sample Size | 3,608 |

Campaign results are hypothetical projections, not observed treatment effects.

## Decision Intelligence and AI

Historical customer behavior and product associations support the design
of personalized recommendation strategies.

The proposed recommendation approach uses behavioral segmentation and
association rules to inform product selection and customer targeting.

AI-assisted tools supported project development and visualization.
The analytical conclusions are grounded in the calculated statistical
results. A trained or experimentally validated AI recommendation model
is not claimed as part of this project.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| DuckDB | Large-scale querying and aggregation |
| Microsoft Excel | Statistical calculations and validation |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Interactive visualizations and campaign simulation |
| Git | Version control |
| GitHub | Source code management and reproducibility |
| Microsoft Azure Static Web Apps | Planned cloud hosting |

## Repository Structure

```text
instacart-marketing-intelligence/
├── analysis/
│   ├── 01_data_audit.py
│   ├── 02_order_validation.py
│   ├── 03_product_validation.py
│   ├── 04_relationship_validation.py
│   ├── 05_shopping_habits.py
│   ├── 06_product_loyalty.py
│   ├── 07_market_basket.py
│   ├── 08_customer_segmentation.py
│   ├── 09_multivariate_analysis.py
│   └── 10_campaign_baseline.py
├── data/
│   └── processed/
├── website/
│   └── index.html
├── requirements.txt
├── .gitignore
└── README.md
```

## Reproducing the Analysis

### Clone the Repository

```bash
git clone https://github.com/nagarisn/instacart-marketing-intelligence.git
cd instacart-marketing-intelligence
```

### Set Up the Python Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Prepare the Dataset

Place the original Instacart CSV files inside `data/raw/`.

### Execute the Analysis

Run the Python scripts in numerical order from the project root.

### View the Dashboard

Open `website/index.html` using a web browser.

## Project Deliverables

- Microsoft Excel workbook containing statistical calculations and analysis
- Interactive marketing intelligence dashboard
- Reproducible Python analysis scripts
- Processed analytical datasets
- Strategic marketing recommendations
- Campaign profitability and experimental design
- [Download Excel Analysis Workbook](https://github.com/nagarisn/instacart-marketing-intelligence/raw/main/Instacart_Analysis.xlsx)

## Live Dashboard

[View Instacart Marketing Intelligence Dashboard](https://brave-stone-09f194010.4.azurestaticapps.net)

Hosted using Microsoft Azure Static Web Apps with automated CI/CD through GitHub Actions.

## Limitations

- The dataset represents historical shopping behavior.
- Recorded shopping intervals are capped at 30 days.
- Customers have different lengths of observed shopping histories.
- Product pricing, revenue, and actual profit margins are unavailable.
- Observational associations do not establish causal relationships.
- Campaign financial projections rely on illustrative assumptions.
- The selected regression variables have limited explanatory power.
- Findings may not generalize to the entire grocery shopping population.

## Acknowledgments

I would like to acknowledge Prof. Shivani Shukla for her guidance and
instruction in Applied Statistics in Marketing at the University of
San Francisco.

## Disclaimer

This project was developed for academic and portfolio purposes.

It is not affiliated with, sponsored by, or endorsed by Instacart.
