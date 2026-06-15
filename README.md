# ESG Risk Analysis Pipeline

**Deepwoods Green Initiatives — AI Automation Engineer Screening Task**

Reads company information from `companies.csv`, sends each company to the **Groq API** using the **Llama 3.3 70B Versatile** model, identifies the company's primary ESG (Environmental, Social, Governance) risk, and saves structured results to `esg_risk_output.csv`.

---

# Quick Start

## 1. Get a Groq API Key

1. Visit https://console.groq.com
2. Create a free account or sign in
3. Navigate to API Keys
4. Create a new API key
5. Copy the generated key

---

## 2. Clone & Install

```bash
git clone https://github.com/YOUR_USERNAME/esg-risk-pipeline.git
cd esg-risk-pipeline

pip install -r requirements.txt
```

---

## 3. Add Your API Key

Create a `.env` file:

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder:

```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxx
```

> Never commit your `.env` file to GitHub.

---

## 4. Run the Pipeline

```bash
python main.py
```

The script will:

1. Load companies from `companies.csv`
2. Send one request per company to Groq
3. Extract ESG risk information
4. Save results incrementally to `esg_risk_output.csv`

Progress is displayed through live console logs.

---

# Workflow

```text
companies.csv
      │
      ▼
Read Company Data
      │
      ▼
Generate ESG Analysis Prompt
      │
      ▼
Groq API
(Llama-3.3-70B-Versatile)
      │
      ▼
Structured JSON Response
      │
      ▼
Validate & Parse JSON
      │
      ▼
Save Results
(esg_risk_output.csv)
```

---

# Output Format

| Column           | Description                          |
| ---------------- | ------------------------------------ |
| company_name     | Company name from input              |
| sector           | Company sector                       |
| country          | Company country                      |
| primary_esg_risk | Most significant ESG risk            |
| risk_category    | Environmental, Social, or Governance |
| summary          | Two-sentence explanation             |

---

# Example Output

```csv
company_name,sector,country,primary_esg_risk,risk_category,summary
Tata Steel Ltd,Steel,India,Carbon Emissions,Environmental,Steel production generates significant greenhouse gas emissions. Regulatory pressure may increase compliance costs in the future.
```

---

# Features

* Uses Groq's high-speed inference platform
* Powered by Llama 3.3 70B Versatile
* Automated ESG risk identification
* Structured JSON output
* CSV export for further analysis
* Logging for real-time monitoring
* Error handling prevents pipeline crashes
* Incremental result saving
* Environment-variable based API key management
* Rate-limit friendly with 1-second delay between requests

---

# Error Handling

The pipeline is designed to continue processing even if individual API calls fail.

If an error occurs:

```csv
ERROR,ERROR,API call failed.
```

will be written for that company while the remaining companies continue processing.

Examples of handled failures:

* Invalid API key
* Rate limiting
* API downtime
* Invalid JSON responses
* Network interruptions

---

# Project Structure

```text
esg-risk-pipeline/
│
├── main.py
├── companies.csv
├── esg_risk_output.csv
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# Dependencies

Install using:

```bash
pip install -r requirements.txt
```

Required libraries:

```text
groq
python-dotenv
```

Example requirements.txt:

```text
groq
python-dotenv
```

---

# Environment Variables

| Variable     | Description                 |
| ------------ | --------------------------- |
| GROQ_API_KEY | Groq API authentication key |

Example:

```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxx
```

---

# Model Configuration

```python
model="llama-3.3-70b-versatile"
temperature=0.2
max_tokens=300
```

These settings prioritize:

* Consistent outputs
* Structured JSON generation
* Reduced randomness
* Fast inference

---

# Logging Example

```text
11:36:58 [INFO] Loaded 15 companies
11:36:59 [INFO] [1/15] Processing Tata Steel Ltd
11:37:00 [INFO] ✓ Success: Tata Steel Ltd
11:37:01 [INFO] [2/15] Processing Infosys Ltd
11:37:02 [INFO] ✓ Success: Infosys Ltd
11:37:15 [INFO] Finished successfully.
11:37:15 [INFO] Output saved to esg_risk_output.csv
```

---

# Notes

* Input file must contain the columns:

  * company_name
  * sector
  * country

* The model is prompted to return only valid JSON.

* A 1-second delay is included between API calls to avoid excessive request rates.

* Results are saved immediately after each successful company analysis, minimizing data loss if execution stops unexpectedly.
