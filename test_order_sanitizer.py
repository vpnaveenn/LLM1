import pytest
import json
from order_sanitizer import sanitize_order, DUMMY_PRICES

def test_sanitize_order_success():
    """Tests a successful payload sanitization."""
    payload = {
        "orderId": "12345",
        "customerEmail": "test@example.com",
        "items": [
            {"itemId": "item001", "quantity": 2},
            {"itemId": "item003", "quantity": 1},
        ],
        "metadata": {"notes": "This is a test order."}
    }
    sanitized_json = sanitize_order(payload)
    sanitized_data = json.loads(sanitized_json)

    assert sanitized_data["orderId"] == "12345"
    assert sanitized_data["customerEmail"] == "test@example.com"
    assert len(sanitized_data["items"]) == 2

    expected_total = (DUMMY_PRICES["item001"] * 2) + (DUMMY_PRICES["item003"] * 1)
    assert sanitized_data["totalAmount"] == round(expected_total, 2)
    assert "metadata" not in sanitized_data

def test_missing_required_field():
    """Tests for a missing required field."""
    payload = {
        "customerEmail": "test@example.com",
        "items": []
    }
    with pytest.raises(ValueError, match="Missing required field: orderId"):
        sanitize_order(payload)

def test_invalid_email():
    """Tests for an invalid email format."""
    payload = {
        "orderId": "12345",
        "customerEmail": "not-an-email",
        "items": []
    }
    with pytest.raises(ValueError, match="Invalid email format"):
        sanitize_order(payload)

def test_html_in_notes():
    """Tests for HTML content in notes, which should be rejected."""
    payload = {
        "orderId": "12345",
        "customerEmail": "test@example.com",
        "items": [],
        "metadata": {"notes": "<script>alert('xss')</script>"}
    }
    with pytest.raises(ValueError, match="HTML or script content detected in notes"):
        sanitize_order(payload)

def test_safe_notes_are_ignored():
    """Tests that safe notes are ignored and not included in the output."""
    payload = {
        "orderId": "12345",
        "customerEmail": "test@example.com",
        "items": [],
        "metadata": {"notes": "This is a safe note."}
    }
    sanitized_json = sanitize_order(payload)
    sanitized_data = json.loads(sanitized_json)
    assert "metadata" not in sanitized_data
    assert sanitized_data["totalAmount"] == 0

def test_metadata_without_notes():
    """Tests a payload with metadata but no 'notes' field."""
    payload = {
        "orderId": "12345",
        "customerEmail": "test@example.com",
        "items": [],
        "metadata": {"other_field": "some_value"}
    }
    sanitized_json = sanitize_order(payload)
    sanitized_data = json.loads(sanitized_json)
    assert "metadata" not in sanitized_data

def test_item_missing_key():
    """Tests an item in the payload that is missing a required key."""
    payload = {
        "orderId": "12345",
        "customerEmail": "test@example.com",
        "items": [{"itemId": "item001"}]  # Missing 'quantity'
    }
    with pytest.raises(ValueError, match="Each item must have 'itemId' and 'quantity'"):
        sanitize_order(payload)

def test_item_not_in_db():
    """Tests an item with an ID that is not in the price database."""
    payload = {
        "orderId": "12345",
        "customerEmail": "test@example.com",
        "items": [{"itemId": "unknown_item", "quantity": 1}]
    }
    with pytest.raises(ValueError, match="Item with ID 'unknown_item' not found in price database."):
        sanitize_order(payload)

def test_invalid_quantity():
    """Tests an item with an invalid quantity (e.g., negative)."""
    payload = {
        "orderId": "12345",
        "customerEmail": "test@example.com",
        "items": [{"itemId": "item001", "quantity": -1}]
    }
    with pytest.raises(ValueError, match="Item quantity must be a non-negative number."):
        sanitize_order(payload)

def test_items_not_a_list():
    """Tests a payload where 'items' is not a list."""
    payload = {
        "orderId": "12345",
        "customerEmail": "test@example.com",
        "items": "not-a-list"
    }
    with pytest.raises(ValueError, match="'items' must be a list"):
        sanitize_order(payload)
