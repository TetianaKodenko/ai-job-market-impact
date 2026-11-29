# AI Exposure Across Occupations and Skills (IT Industry)

An interactive Streamlit dashboard exploring how exposed 38 IT occupations and 358 underlying skills are to AI—combining real-world AI usage data, skill resilience ratings, and U.S. labor market metrics.

🔗 **Live Dashboard:** [Open in Streamlit](<https://ai-job-resilience.streamlit.app/>)

---

## Project Question
**How exposed are different occupations and skills to AI, and what can we learn from the data?**

Rather than predicting who will lose their job, this tool makes public occupational and labor market data easy to explore so students and career switchers can compare roles using evidence.

---

## Data Sources
* **O*NET Database (8 tables):** `Occupation Data`, `Task Statements`, and 6 skill/trait tables (`Skills`, `Knowledge`, `Abilities`, `Technology Skills`, `Work Activities`, `Work Context`) covering 38 detailed IT occupations and 358 unique skills.
* **Hugging Face — Anthropic Economic Index (`labor_market_impacts`):**
  * `job_exposure`: Observed AI exposure (0–1 scale) across 21 IT occupation groups.
  * `task_penetration`: Task-level AI usage across 17,998 O*NET tasks.
* **U.S. Bureau of Labor Statistics (BLS):** Median annual wage, 2025–2035 employment growth projections, and annual job openings for 21 IT occupation groups.

---

## Workflow & Tools
* **Data Quality & Fact-Checking:** Used **Databricks agent** for initial data exploration, fast fact checks, and quality checks across raw datasets.
* **Cleaning, Scoring & Development:** Built all Jupyter notebooks, data pipelines, and the Streamlit app in **VS Code** (using GitHub Copilot for syntax assistance).
* **Version Control & Deployment:** Managed project files and iterations with **GitHub** and deployed the live dashboard on **Streamlit Community Cloud**.

---

## Methodology
1. **Skill AI Resilience Scoring (5–95):** Each of the 358 unique O*NET elements was categorized and scored based on rule clarity, required business/system context, and cost of mistakes:
   * **Low (5–49):** Routine text, basic code, and simple math that AI tools already generate.
   * **Medium (50–64):** Software and technical systems where AI assists, but humans verify and connect the work.
   * **High (65–95):** Leadership, human interaction, and real-world accountability.
2. **Occupation AI Resilience Score (0–100):**
   * Hugging Face `job_exposure` (0–1) was inverted onto a 0–100 resilience scale: `(1 - exposure) * 100`.
   * Each occupation's skill scores were averaged first so roles with more listed skills do not outweigh task exposure.
   * Final occupation score = **50% converted Hugging Face resilience + 50% average skill resilience**.
3. **Data Linking:** Datasets were joined via 6-digit SOC occupation codes and exact O*NET task descriptions.

---

## Key Limitations
* **U.S. Labor Market Only:** Wages, growth projections, and openings reflect U.S. conditions and do not directly translate to Sweden or the EU.
* **Granularity Differences:** O*NET defines 38 detailed IT roles while BLS and Hugging Face group them into 21 broader categories, meaning some roles share market and exposure figures.
* **Heuristic Scoring:** AI Resilience scores combine empirical task exposure with structured skill rubrics and should be read as exploratory estimates rather than predictions.

---

## Repository Structure
```text
├── app.py                  # Main Streamlit dashboard application
├── data/
│   └── clean/              # Processed CSV datasets used by the dashboard
│       ├── master_occupations.csv
│       ├── master_tasks.csv
│       └── master_skills.csv
├── notebooks/              # Data cleaning, scoring, and merging notebooks
├── pyproject.toml          # Project metadata & dependencies
└── requirements.txt        # Python dependencies for Streamlit Cloud
