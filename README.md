# ESG Risk Analysis Pipeline

**Deepwoods Green Initiatives — AI Automation Engineer Screening Task**

Reads 15 companies from `companies.csv`, calls the **Google Gemini 1.5 Flash** API once per company to identify its primary ESG risk, and writes structured results to `esg_risk_output.csv`.

---

## Quick Start

### 1. Get a free Gemini API key
1. Go to https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click **Create API key** and copy it

### 2. Clone & install

```bash
git clone https://github.com/YOUR_USERNAME/esg-risk-pipeline.git
cd esg-risk-pipeline
pip install -r requirements.txt
```

### 3. Add your API key

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder:
```
GEMINI_API_KEY=AIza...your_key_here
```

> **Never commit `.env`** — it is already in `.gitignore`.

### 4. Run

```bash
python main.py
```

You'll see live progress logs. Results are saved to `esg_risk_output.csv`.

---

## Output Format

| Column | Description |
|---|---|
| `company_name` | Same as input |
| `sector` | Same as input |
| `country` | Same as input |
| `primary_esg_risk` | Main ESG risk identified by Gemini |
| `risk_category` | One of: `Environmental`, `Social`, `Governance` |
| `summary` | 2-sentence explanation |

---

## Features

- Uses **Gemini 1.5 Flash** (free tier, no credit card needed)
- Structured JSON enforced via prompt design + validation
- Graceful error handling — one failure never crashes the run
- Incremental CSV saves — partial results preserved if script stops early
- 1-second delay between calls to respect rate limits

---

## Project Structure

```
esg-risk-pipeline/
├── main.py                # Pipeline entry point
├── companies.csv          # Input (15 Indian companies)
├── esg_risk_output.csv    # Generated output (commit this!)
├── requirements.txt       # python-dotenv only
├── .env.example           # API key template
├── .gitignore             # Excludes .env
└── README.md              # This file
```

---

## Dependencies

Only **one** external library needed:
- `python-dotenv` — loads `.env` into environment variables

The Gemini API is called directly via Python's built-in `urllib` — no extra SDK required.
