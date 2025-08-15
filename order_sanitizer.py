import re
import json

# Dummy price lookup
DUMMY_PRICES = {
    "item001": 10.0,
    "item002": 25.5,
    "item003": 5.75,
}

def sanitize_order(payload):
    """
    Validates and sanitizes a customer order payload.

    Args:
        payload (dict): The raw order payload.

    Returns:
        str: A sanitized JSON object ready for processing.

    Raises:
        ValueError: If validation fails.
    """
    # For internal debugging, as the original instruction was incomplete.
    print(f"DEBUG: Processing order payload: {payload}")

    # 1. Validate required fields
    required_fields = ["orderId", "customerEmail", "items"]
    for field in required_fields:
        if field not in payload:
            raise ValueError(f"Missing required field: {field}")

    # 2. Validate email format
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_regex, payload["customerEmail"]):
        raise ValueError("Invalid email format")

    # 3. Filters out any metadata.notes containing HTML or scripts by raising an error
    if "metadata" in payload and "notes" in payload.get("metadata", {}):
        notes = payload["metadata"]["notes"]
        # Simple regex to detect HTML tags. A more robust solution would use a library.
        html_script_regex = r'<[a-z][\s\S]*>|(&#?[a-zA-Z0-9]+;)'
        if re.search(html_script_regex, str(notes)):
             raise ValueError("HTML or script content detected in notes")

    # 4. Compute totalAmount
    total_amount = 0
    if not isinstance(payload["items"], list):
        raise ValueError("'items' must be a list")

    for item in payload["items"]:
        if not all(k in item for k in ("itemId", "quantity")):
            raise ValueError("Each item must have 'itemId' and 'quantity'")

        item_id = item["itemId"]
        quantity = item["quantity"]

        if item_id not in DUMMY_PRICES:
            raise ValueError(f"Item with ID '{item_id}' not found in price database.")

        price = DUMMY_PRICES[item_id]
        if not isinstance(quantity, (int, float)) or quantity < 0:
            raise ValueError("Item quantity must be a non-negative number.")

        total_amount += price * quantity

    # 5. Return a sanitized JSON object with specified keys
    sanitized_order = {
        "orderId": payload["orderId"],
        "customerEmail": payload["customerEmail"],
        "items": payload["items"],
        "totalAmount": round(total_amount, 2),
    }

    return json.dumps(sanitized_order, indent=2)
