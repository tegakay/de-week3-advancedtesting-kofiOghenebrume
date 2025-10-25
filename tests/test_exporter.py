import pytest
from order_pipeline.exporter import Exporter
from order_pipeline.product import ProductEntry
import os

output_path = os.path.join(os.path.dirname(__file__), "..", "shoplink_clean.json")
output_path = os.path.abspath(output_path)



@pytest.fixture
def sample_agg_data():
    return [{
            "total_revenue": 100,
            "average_revenue": 40,
            "total_paid": 245,
            "total_pending": 4,
            "total_refunded": 9
        }]

def test_export_agg( sample_agg_data):
    exporter = Exporter(output_path)
    agg_list = [sample_agg_data]
    exporter.export_agg(agg_list)
    

    assert os.path.exists(output_path)
    

    with open(output_path, 'r') as f:
        content = f.read()
        assert '"total_revenue": 100' in content
        assert '"average_revenue": 40' in content
        assert '"total_paid": 245' in content
        assert '"total_pending": 4' in content
        assert '"total_refunded": 9' in content