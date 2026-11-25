import anthropic
import base64
import json
import re


def encode_file(file_bytes: bytes, media_type: str) -> str:
    return base64.standard_b64encode(file_bytes).decode("utf-8")


def extract_fields_from_invoice(file_bytes: bytes, media_type: str) -> dict:
    client = anthropic.Anthropic()

    encoded = encode_file(file_bytes, media_type)

    if media_type == "application/pdf":
        file_block = {
            "type": "document",
            "source": {
                "type": "base64",
                "media_type": "application/pdf",
                "data": encoded,
            },
        }
    else:
        file_block = {
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": media_type,
                "data": encoded,
            },
        }

    prompt = """You are an invoice data extraction assistant.

Extract the following fields from this vendor invoice document.
Return ONLY a valid JSON object with exactly these keys:

{
  "invoice_dollars": <total invoice dollar amount as a float>,
  "invoice_quantity": <total quantity on this invoice as an integer>,
  "Freight": <freight/shipping cost as a float>,
  "total_item_quantity": <total item quantity across all line items as an integer>,
  "total_item_dollars": <total dollar value of all line items as a float>
}

Rules:
- If a field is not found, use null for that field.
- Do not include any explanation, markdown, or extra text — only the JSON object.
- All numeric values must be numbers, not strings.
"""

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=512,
        messages=[
            {
                "role": "user",
                "content": [
                    file_block,
                    {"type": "text", "text": prompt},
                ],
            }
        ],
    )

    raw = response.content[0].text.strip()
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)

    extracted = json.loads(raw)
    return extracted