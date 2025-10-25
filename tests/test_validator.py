import pytest
import os
import csv
from order_pipeline.validator import Validator
from order_pipeline.product import ProductEntry

# sample cases for validator row
@pytest.fixture
def valid_row():
    return [{
        "order_id": "ORD001",
        "timestamp": "2025-01-01T12:00:00Z",
        "item": "book",
        "quantity": "2",
        "price": "$15.00",
        "payment_status": "paid",
        "total": "$30.00"
    },{
        "order_id": "ORD002",
        "timestamp": "2025-01-01T12:00:00Z",
        "item": "book",
        "quantity": "2",
        "price": "$15.00",
        "payment_status": "pending",
        "total": "$30.00"
    }]

@pytest.fixture
def bad_rows():
    return [
        {
            "order_id": "ORD003",
            "timestamp": "2025-01-01T12:00:00Z",
            "item": "book",
            "quantity": "2",
            "price": "$15.00",
            "payment_status": "paid"
        },
        {
            "order_id": "ORD004",
            "timestamp": "2025-01-01T12:00:00Z",
            "item": "book",
            "quantity": "two",
            "price": "$15.00",
            "payment_status": "paid",
            "total": "$30.00"
        },
        {
            "order_id": "ORD005",
            "timestamp": "2025-01-01T12:00:00Z",
            "item": "book",
            "quantity": "2",
            "price": "-$15.00",
            "payment_status": "paid",
            "total": "$30.00"
        }
    ]

def test_to_number_valid_inputs():
    validator = Validator()
    assert validator._to_number(100) == 100.0
    assert validator._to_number(42.5) == 42.5
    assert validator._to_number("123") == 123.0
    assert validator._to_number("45.67") == 45.67

def test_to_number_invalid_inputs():
    validator = Validator()
    assert validator._to_number("") is None
    assert validator._to_number(None) is None
    assert validator._to_number("abc") is None
    assert validator._to_number(True) is None
    assert validator._to_number([]) is None
    assert validator._to_number({"x": 1}) is None

def test_validate_strips_dollar_sign():
    validator = Validator()
    assert validator._remove_first_char_if_not_digit("$100") == "100"
    assert validator._remove_first_char_if_not_digit("€45.67") == "45.67"
    assert validator._remove_first_char_if_not_digit("100") == "100"

def test_validator_accepts_good_rows(valid_row):
    v = Validator()
    valid = v.validate(valid_row)
    assert len(valid) == 2
    assert all(isinstance(r, ProductEntry) for r in valid)

def test_validator_handles_bad_rows(bad_rows):
    v = Validator()
    out = v.validate(bad_rows)
    assert out == []

