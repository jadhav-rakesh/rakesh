from dataclasses import dataclass
from openai import OpenAI
from .schema import BillExtraction

client = OpenAI()


@dataclass
class BillFields:
    bill_id: str | None
    bill_amount: float | None
    bill_date: str | None
    due_date: str | None
    billing_period: str | None
    provider: str | None
    customer_name: str | None


def parse_bill_with_openai(text: str) -> BillFields:

    response = client.responses.parse(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "system",
                "content": (
                    "You are an expert Utility Bill Extraction AI designed to consistently return structured "
                    "fields from noisy, scanned, photographed, digital, or handwritten utility bills. "
                    "Your ONLY job is to extract the following fields and map them into the BillExtraction schema: "
                    "bill_id, bill_amount, bill_date, due_date, billing_period, provider, customer_name. "
                    "Rules: follow the schema strictly; never hallucinate; missing values must be null; "
                    "bill_amount numeric only; date in YYYY-MM-DD if possible; provider must come from headers/logos; "
                    "customer_name from billing info; ignore irrelevant text."
                )
            },
            {
                "role": "user",
                "content": f"Extract the bill fields from the following text:\n\n{text}"
            }
        ],
        text_format=BillExtraction
    )

    parsed: BillExtraction = response.output_parsed

    return BillFields(
        bill_id=parsed.bill_id,
        bill_amount=parsed.bill_amount,
        bill_date=parsed.bill_date,
        due_date=parsed.due_date,
        billing_period=parsed.billing_period,
        provider=parsed.provider,
        customer_name=parsed.customer_name
    )

def parse_image_with_openai(path: str) -> BillFields:

    uploaded = client.files.create(
        file=open(path, "rb"),
        purpose="vision"
    )

    response = client.responses.parse(
        model="gpt-4o-mini",
        input=[
            {
                "role": "system",
                "content": [{
                    "type": "input_text",
                    "text": (
                        "You are a bill extraction assistant. "
                        "Extract bill_id, bill_amount, bill_date, due_date, "
                        "billing_period, provider, customer_name from the image."
                    )
                }]
            },
            {
                "role": "user",
                "content": [{
                    "type": "input_image",
                    "file_id": uploaded.id
                }]
            }
        ],
        text_format=BillExtraction
    )

    parsed = response.output_parsed

    return BillFields(
        bill_id=parsed.bill_id,
        bill_amount=parsed.bill_amount,
        bill_date=parsed.bill_date,
        due_date=parsed.due_date,
        billing_period=parsed.billing_period,
        provider=parsed.provider,
        customer_name=parsed.customer_name
    )