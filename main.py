
import csv
import json
import os
import time
import logging

from dotenv import load_dotenv
from groq import Groq



load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)

log = logging.getLogger(__name__)

INPUT_FILE = "companies.csv"
OUTPUT_FILE = "esg_risk_output.csv"

OUTPUT_FIELDNAMES = [
    "company_name",
    "sector",
    "country",
    "primary_esg_risk",
    "risk_category",
    "summary",
]


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def read_companies():

    with open(
        INPUT_FILE,
        newline="",
        encoding="utf-8"
    ) as file:

        return list(csv.DictReader(file))


def build_prompt(company):

    return f"""
You are an ESG risk analyst.

Analyze the company below and identify its single most significant ESG risk.

Company: {company['company_name']}
Sector: {company['sector']}
Country: {company['country']}

Return ONLY valid JSON.

{{
    "primary_esg_risk": "",
    "risk_category": "",
    "summary": ""
}}

Rules:
- risk_category must be Environmental, Social, or Governance
- summary must be exactly 2 sentences
- do not return markdown
- do not return explanations outside JSON
"""


def call_llm(prompt):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=300
    )

    return response.choices[0].message.content



def parse_response(text):

    text = text.strip()

    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    return json.loads(text)



def main():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found in .env"
        )

    companies = read_companies()

    log.info(
        "Loaded %d companies",
        len(companies)
    )

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as output_file:

        writer = csv.DictWriter(
            output_file,
            fieldnames=OUTPUT_FIELDNAMES
        )

        writer.writeheader()

        for index, company in enumerate(
            companies,
            start=1
        ):

            company_name = company["company_name"]

            log.info(
                "[%d/%d] Processing %s",
                index,
                len(companies),
                company_name
            )

            try:

                prompt = build_prompt(company)

                raw_response = call_llm(prompt)

                result = parse_response(
                    raw_response
                )

                writer.writerow({
                    "company_name":
                        company["company_name"],

                    "sector":
                        company["sector"],

                    "country":
                        company["country"],

                    "primary_esg_risk":
                        result["primary_esg_risk"],

                    "risk_category":
                        result["risk_category"],

                    "summary":
                        result["summary"]
                })

                log.info(
                    "✓ Success: %s",
                    company_name
                )

            except Exception as e:

                log.error(
                    "✗ Failed: %s | %s",
                    company_name,
                    str(e)
                )

                writer.writerow({
                    "company_name":
                        company["company_name"],

                    "sector":
                        company["sector"],

                    "country":
                        company["country"],

                    "primary_esg_risk":
                        "ERROR",

                    "risk_category":
                        "ERROR",

                    "summary":
                        "API call failed."
                })

            time.sleep(1)

    log.info(
        "Finished successfully."
    )

    log.info(
        "Output saved to %s",
        OUTPUT_FILE
    )

if __name__ == "__main__":
    main()
