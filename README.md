# Project Health Reporting Agent

## Overview

The Project Health Reporting Agent is an AI-powered system that automatically analyzes project plans, determines overall project health using a deterministic RAG (Red-Amber-Green) framework, and generates executive-level project reports.

The solution combines rule-based decision making with Large Language Models (Google Gemini) to produce explainable project health assessments and portfolio-level executive insights.

---

# Features

### Phase 1 – Project Health Framework

* Deterministic Health Score (0–100)
* Business Rule Engine
* RAG Classification (Green / Amber / Red)
* Confidence Score
* Missing Data Detection

Health is evaluated using:

* Project completion
* Schedule health
* Critical tasks
* Critical task delays
* Schedule variance
* Task RAG distribution
* On-hold tasks
* Project risk
* Recent project comments

---

### Phase 2 – AI Project Health Agent

For every project plan, the agent automatically:

* Reads Microsoft Excel project plans
* Extracts project metrics
* Calculates Health Score
* Determines RAG status
* Generates executive-level explanations
* Handles missing or incomplete information gracefully
* Saves structured weekly reports as JSON

---

### Phase 3 – Portfolio Intelligence

The monthly reporting pipeline:

* Reads all weekly project reports
* Identifies portfolio-wide trends
* Detects emerging risks
* Generates executive recommendations
* Produces a PowerPoint presentation (5–7 slides)

---

# Project Structure

```text
project-health-agent/

├── data/
│   └── S2P Project.xlsx
│
├── outputs/
│   ├── weekly_reports/
│   └── presentation/
│
├── src/
│   ├── data_loader.py
│   ├── feature_extractor.py
│   ├── rag_engine.py
│   ├── llm_agent.py
│   ├── portfolio_analyzer.py
│   ├── portfolio_llm.py
│   ├── ppt_generator.py
│   ├── main.py
│   └── monthly_report.py
│
├── .env
├── requirements.txt
└── README.md
```

---

# Technology Stack

* Python 3.11+
* Pandas
* NumPy
* Google Gemini API
* python-pptx
* python-dotenv

---

# Installation

Clone the repository

```bash
git clone <repository-url>

cd project-health-agent
```

Create a virtual environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

Example:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

# Running the Weekly Project Health Agent

Place the project plan Excel file inside the `data/` directory.

Run:

```bash
cd src

python main.py
```

The agent performs the following:

1. Loads the project plan
2. Extracts project metrics
3. Calculates Health Score
4. Determines RAG status
5. Generates an AI executive summary
6. Saves the weekly report as JSON

Output:

```text
outputs/
    weekly_reports/
        <ProjectName>.json
```

---

# Running the Monthly Portfolio Report

Ensure multiple weekly JSON reports are available in:

```text
outputs/weekly_reports/
```

Run:

```bash
cd src

python monthly_report.py
```

The monthly pipeline:

* Reads all weekly reports
* Analyzes portfolio trends
* Identifies risks
* Generates recommendations
* Creates an executive PowerPoint presentation

Output:

```text
outputs/
    presentation/
        Monthly_Report.pptx
```

---

# RAG Methodology

The solution uses deterministic business rules to compute a Health Score.

| Health Score | Status |
| ------------ | ------ |
| 80–100       | Green  |
| 60–79        | Amber  |
| Below 60     | Red    |

The AI model explains the result but does not determine it.

---

# Assumptions

* Project plans follow a consistent Excel structure.
* Schedule health and project risk are available.
* Budget and stakeholder sentiment may be unavailable.
* Missing data reduces confidence but does not prevent report generation.

---

# Bonus Features

* Weekly report generation
* Portfolio-level intelligence
* Executive PowerPoint generation
* Graceful handling of incomplete data
* JSON-based reporting pipeline

---

# Future Enhancements

* Automated weekly scheduling (Windows Task Scheduler / Cron)
* Interactive dashboard
* Historical trend analysis
* Budget variance analysis
* Stakeholder sentiment analysis
* Email notifications
* Web-based interface
* Integration with Microsoft Project and Jira

---

# Design Decisions

The solution separates deterministic decision-making from AI reasoning.

1. **Business Rule Engine** computes the Health Score and RAG status using predefined project management rules.
2. **LLM (Google Gemini)** generates executive-level explanations, identifies trends, and recommends actions based on the computed results.
3. **Portfolio Intelligence Layer** aggregates project reports to provide organization-wide insights rather than isolated project summaries.

This hybrid architecture improves transparency, explainability, and consistency while leveraging generative AI for natural language reporting.
