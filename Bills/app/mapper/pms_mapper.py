from typing import Dict
from app.parser.openai_parser import BillFields


def map_to_pms_format(parsed: BillFields, customer_id="UNKNOWN") -> Dict:

    return {
        "customer_id": customer_id,
        "bill_details": {
            "bill_id": parsed.bill_id,
            "amount": parsed.bill_amount,
            "bill_date": parsed.bill_date,
            "due_date": parsed.due_date,
            "billing_period": parsed.billing_period,
            "provider": parsed.provider,
        },
        "customer_name": parsed.customer_name,
        "source": "pms-bill-parser"
    }
