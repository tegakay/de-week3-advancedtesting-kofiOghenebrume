import pytest
from order_pipeline.analyzer import Analyzer

@pytest.fixture
def analyzer():
    return Analyzer()

@pytest.fixture
def sample_data():
    return [
        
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
        },
        {
            "order_id": "ord003",
            "timestamp": "2025-01-02T13:00:00Z",
            "item": "pen",
            "quantity": 5,
            "price": 2.0,
            "payment_status": "refunded",
            "total": 10.0
        },
        {
            "order_id": "ord004",
            "timestamp": "2025-01-02T13:00:00Z",
            "item": "bag",
            "quantity": 7,
            "price": 2.0,
            "payment_status": "paid",
            "total": 14.0
        }
    ]
    

def test_get_summary(analyzer, sample_data):
    summary = analyzer.get_summary(sample_data)
    
    assert summary["total_revenue"] == 44.0  
    assert summary["average_revenue"] == pytest.approx(30, 14)  # 65 / 3
    assert summary["total_paid"] == 2
    assert summary["total_pending"] == 1
    assert summary["total_refunded"] == 1