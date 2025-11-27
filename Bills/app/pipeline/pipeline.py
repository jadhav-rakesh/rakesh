from typing import List, Dict
from dataclasses import asdict
from app.extractor.file_reader import extract_text_from_file, is_image_file
from app.parser.openai_parser import parse_bill_with_openai, parse_image_with_openai
from app.mapper.pms_mapper import map_to_pms_format


def process_bills(file_paths: List[str], customer_id="UNKNOWN") -> List[Dict]:
    """End-to-end pipeline: Extract → Parse → Map"""

    results = []

    for path in file_paths:

        # If it's an image, use Vision model
        if is_image_file(path):
            parsed = parse_image_with_openai(path)

        else:
            # Extract text
            text = extract_text_from_file(path)
            parsed = parse_bill_with_openai(text)

        # Map to PMS format
        pms_json = map_to_pms_format(parsed, customer_id)

        results.append({
            "file": path,
            "parsed_fields": asdict(parsed),
            "pms_payload": pms_json
        })

    return results
