from order_pipeline.transformer import Transformer
from order_pipeline.product import ProductEntry
import pytest

@pytest.fixture
def sample_records():
    return [
        ProductEntry(order_id="ORD001", timestamp="2025-01-01T12:00:00Z", item="Book", quantity=2, price=15.0, payment_status=" Paid ", total=30.0),
        ProductEntry(order_id="ORD002", timestamp="2025-01-02T13:00:00Z", item="Pen", quantity=5, price=2.0, payment_status="PENDING", total=10.0)
    ]

def test_normalize_payment_status():
    transformer = Transformer()
    assert transformer._normalize_payment_status(" Paid ") == "paid"
    assert transformer._normalize_payment_status("PENDING") == "pending"
    assert transformer._normalize_payment_status(" Refunded ") == "refunded"

def test_get_total():
    transformer = Transformer()
    assert transformer._get_total(2, 15.0) == 30.0
    assert transformer._get_total(3, 10.5) == 31.5
    assert transformer._get_total(0, 100.0) == 0.0

def test_transform(sample_records):
    transformer = Transformer()
    transformed = transformer.transform(sample_records)
    
    expected_output = [
        {
            "order_id": "ord001",
            "timestamp": "2025-01-01T12:00:00Z",
            "item": "book",
            "quantity": 2,
            "price": 15.0,
            "payment_status": "paid",
            "total": 30.0
        },
        {
            "order_id": "ord002",
            "timestamp": "2025-01-02T13:00:00Z",
            "item": "pen",
            "quantity": 5,
            "price": 2.0,
            "payment_status": "pending",
            "total": 10.0
        }
    ]
    
    assert transformed == expected_output