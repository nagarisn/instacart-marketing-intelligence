# Instacart Marketing Intelligence

### Understanding Grocery Shopping Behavior & Driving Data-Informed Marketing Decisions

**Author:** Sethu Kruthin  
**University:** University of San Francisco  
**Program:** MS in Marketing Intelligence  
**Course:** Applied Statistics in Marketing  
**Semester:** Fall 2026

## Project Overview

This project analyzes historical Instacart grocery transactions to understand
customer shopping habits, purchasing frequency, product loyalty, basket
associations, and opportunities for personalized marketing.

The objective is to translate large-scale transactional data into actionable
marketing decisions that improve customer engagement, repeat purchases, and
cross-selling opportunities while considering statistical uncertainty and
campaign profitability.

## Dataset

The analysis uses the historical Instacart grocery shopping dataset.

| Dataset characteristic | Count |
|---|---:|
| Customers | 206,209 |
| Total orders | 3,421,083 |
| Historical prior orders | 3,214,874 |
| Prior product-order records | 32,434,489 |
| Products in catalog | 49,688 |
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
- Product and department reorder analysis
- Market basket analysis: support, confidence, and lift
- Behavioral customer segmentation
- Multiple linear regression
- Historical campaign baseline estimation
- Campaign profitability and sensitivity analysis
- A/B testing and statistical power analysis

## Key Findings

- Approximately 59% of historical product-order records represent repeat purchases.
- Although the median historical shopping interval is seven days, more than
  half of customers have an average recorded shopping interval exceeding
  fourteen days.
- Among 50,731 eligible customers, later shopping intervals were approximately
  0.77 days shorter than earlier intervals
  (95% CI: -0.82 to -0.72 days).
- Products added first to the cart exhibited a higher reorder rate than
  products added last.
- Market basket analysis identified cross-selling opportunities involving
  products with strong purchasing associations.
- The multiple regression model explained approximately 1.18% of basket-size
  variation, indicating limited predictive power from the selected variables.
- The proposed cross-selling campaign requires approximately 2.64 percentage
  points of incremental conversion lift to break even under the assumed costs.

## Strategic Marketing Recommendations

- Personalize replenishment reminders based on individual shopping frequency.
- Prioritize previously purchased products in personalized shopping suggestions.
- Use market basket associations to identify relevant cross-selling opportunities.
- Differentiate marketing strategies across customer behavior segments.
- Validate recommendation effectiveness and profitability through randomized
  experiments before implementing campaigns at scale.

## Campaign Experiment

A proposed randomized A/B test evaluates whether contextual product
recommendations improve conversion relative to an untreated control group.

| Experimental parameter | Value |
|---|---:|
| Historical held-out baseline conversion | 10.22% |
| Minimum detectable absolute lift | 3 percentage points |
| Significance level | 5% |
| Statistical power | 80% |
| Required customers per group | 1,804 |
| Total required sample size | 3,608 |

Campaign results are hypothetical projections, not observed treatment effects.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| DuckDB | Large-scale querying and aggregation |
| Microsoft Excel | Statistical calculations and validation |
| HTML, CSS, JavaScript | Interactive analytical dashboard |
| Git and GitHub | Version control and reproducibility |
| Microsoft Azure Static Web Apps | Planned cloud deployment |

## Repository Structure

```text
instacart-marketing-intelligence/
├── analysis/          # Python analysis scripts
├── data/
│   └── processed/     # Processed analytical datasets
├── website/
│   └── index.html     # Interactive dashboard
├── requirements.txt  # Python dependencies
├── .gitignore
└── README.md
```

## Reproducing the Analysis

Clone the repository:

```bash
git clone https://github.com/nagarisn/instacart-marketing-intelligence.git
cd instacart-marketing-intelligence
```

Create a Python virtual environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Place the original Instacart CSV files inside `data/raw/`.

Run the Python scripts in numerical order from the project root.

## Project Deliverables

- Excel workbook containing statistical calculations and analysis
- Interactive marketing intelligence dashboard
- Reproducible Python analysis scripts
- Strategic marketing recommendations and experimental design

The Excel workbook and live dashboard links will be added upon final deployment.

## Limitations

- The dataset represents historical shopping behavior.
- Recorded shopping intervals are capped at 30 days.
- Product pricing, revenue, and actual profit margins are unavailable.
- Observational associations do not establish causal relationships.
- Campaign financial projections rely on illustrative assumptions.
- Findings may not generalize to the entire grocery shopping population.

## Disclaimer

This project was developed for academic and portfolio purposes.
It is not affiliated with or endorsed by Instacart.
