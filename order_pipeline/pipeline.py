import  os
from typing import List, Dict, Any, Optional, Iterable
import logging


# path = os.path.join(os.path.dirname(__file__), "..", "shoplink.json")
# path = os.path.abspath(path)

# output_path = os.path.join(os.path.dirname(__file__), "..", "shoplink_clean.json")
# output_path = os.path.abspath(output_path)

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")


from order_pipeline.reader import Reader
from order_pipeline.validator import Validator
from order_pipeline.analyzer import Analyzer
from order_pipeline.exporter import Exporter
from order_pipeline.transformer import Transformer
from order_pipeline.product import ProductEntry

# from product import ProductEntry

# from reader import Reader
# from validator import Validator
# from typing import List, Dict, Any
# from analyzer import Analyzer
# from exporter import Exporter
# from transformer import Transformer

class SHOPLinkETL:

    def __init__(self, input_path: str, output_path: str):
        self.reader = Reader(input_path, format="json")
        self.validator = Validator()
        self.transformer = Transformer()
        self.analyzer = Analyzer()
        self.exporter = Exporter(output_path)

    def run(self) -> Dict[str, Any]:
        logger.info("Starting SHOPLinkETL run")
        raw = list(self.reader.read())

        logger.info("Read %d raw rows", len(raw))
        valid = self.validator.validate(raw)

        logger.info("Validated %d rows", len(valid))
        transformed = self.transformer.transform(valid)

        logger.info("Transformed to %d rows", len(transformed))
        agg = self.analyzer.get_summary(transformed)

        logger.info("Aggregated into %d flight groups", len(agg))
        # self.exporter.export_agg(agg) [analyzed]
        self.exporter.export_agg([agg])
 



# def main():
#     reader = Reader(path, format="json")
#     # print(reader)
#     # Validator constructor requires arguments in this repo — pass dummy values, validate() doesn't use them
#     validator = Validator()
#     transformer = Transformer()
#     analyzer = Analyzer()
#     exporter = Exporter(output_path)

#     rows = list(reader.read())
#     # print(rows)
#     valid = validator.validate(rows)
#     # print(valid)
#     transformed = transformer.transform(valid)
#     # # print('zzz')
#     # print(transformed)
#     analyzed = analyzer.get_summary(transformed)
#     print(analyzed)
#     exporter.export_agg([analyzed])



if __name__ == "__main__":
    record =ProductEntry(order_id="123", timestamp="2025-01-01T12:00:00Z", item="book", quantity=2, price=15.0, payment_status="paid", total=30.0)
    print(record)


   