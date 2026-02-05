# Hospital No-Shows: Utilization & Revenue Exposure

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=Streamlit&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=flat&logo=postgresql&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-blue.svg)

![alt text](app/assets/github_banner.png)

Patient appointment no-shows create significant operational inefficiencies in healthcare systems by reducing clinical utilization, increasing administrative workload, and delaying revenue realization.

This project presents an **end-to-end operational intelligence dashboard** that analyzes hospital appointment data to quantify utilization loss, identify high-risk scheduling patterns, measure provider-level capacity impact, and estimate financial exposure.

## Overview
The system includes a **strategy simulation module** to evaluate potential operational interventions and projected revenue recovery, supporting data-driven administrative decision-making.

---
## Dashboard Preview
![alt text](app/assets/app_landing.png)
![alt text](app/assets/operations_sample.png)

### Use Cases:
* **Improve Efficiency:** Optimize appointment utilization.
* **Identify Risk:** Detect high-risk scheduling windows.
* **Operational Focus:** Prioritize provider-level interventions.
* **Revenue Protection:** Reduce leakage from missed visits.

---

## Key Features
* **Executive KPI Overview:** Total appointments, no-show rate, utilization loss, and revenue exposure metrics.
* **Operational Risk Pattern Detection:** Hourly no-show trend analysis to identify high-risk scheduling windows.
* **Provider-Level Impact Analysis:** Doctor-level lost capacity measurement.
* **Revenue Exposure Modeling:** Billing outcome analysis with payment-status risk visualization.
* **Intervention Simulation Engine:** Scenario-based simulation to estimate recovered appointment slots and projected revenue improvement.
* **Operational Action Recommendation Panel:** Data-driven focus areas for healthcare administrators.

---

## Tech Stack
* **Language:** Python
* **Dashboard Framework:** Streamlit
* **Analytical Modeling:** PostgreSQL / SQL Views
* **Data Processing:** Pandas
* **Visualizations:** Plotly

---

## Project Structure
```text
hospital-no-show-dashboard/
│
├── app/
│   ├── app.py                # Main application entry point
│   ├── db.py                 # Database connection layer
│   └── assets/               # Static assets
│
├── data/                     # Local data storage
├── sql/
│   ├── Schema.sql            # Database schema definitions
│   ├── Analysis.sql          # Analytical modeling layer
│   ├── Views.sql             # Semantic / reporting layer
│   └── Data_Validation.sql   # Quality assurance scripts
│
├── notebooks/                # Exploratory analysis
│
├── requirements.txt          # Project dependencies
├── README.md
└── LICENSE
```

## Running Locally
Clone the repository:

```bash
git clone https://github.com/sheryyy55/hospital-no-show-dashboard.git
cd hospital-no-show-dashboard
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run the application:
```bash
streamlit run app/app.py
```

### Deployment
The dashboard can be deployed directly using Streamlit Community Cloud by connecting your GitHub repository and selecting the following main file path: app/app.py

### Author
Shirin Fathima T | Data Analyst | Healthcare Analytics Portfolio Project 

### License
MIT License — see the LICENSE file for details.