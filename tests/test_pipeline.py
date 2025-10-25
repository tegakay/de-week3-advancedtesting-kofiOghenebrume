from order_pipeline.reader import Reader
from order_pipeline.validator import Validator
from order_pipeline.analyzer import Analyzer
from order_pipeline.exporter import Exporter
from order_pipeline.transformer import Transformer
from order_pipeline.product import ProductEntry
from order_pipeline.pipeline import SHOPLinkETL
import os

path = os.path.join(os.path.dirname(__file__), "..", "shoplink.json")
path = os.path.abspath(path)

output_path = os.path.join(os.path.dirname(__file__), "..", "shoplink_clean.json")
output_path = os.path.abspath(output_path)

def test_e2e_pipeline(tmp_path):
    input_file = path
    output_file = output_path

    etl = SHOPLinkETL(input_path=str(input_file), output_path=str(output_file))
    agg = etl.run()


    assert os.path.exists(output_file)

    with open(output_path, 'r') as f:
        content = f.read()
        assert '"total_revenue": 6044.48' in content
        assert '"average_revenue": 2014.83' in content

