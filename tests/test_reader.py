import pytest
from order_pipeline.reader import Reader
import os
import csv


path = os.path.join(os.path.dirname(__file__), "..", "shoplink.json")
path = os.path.abspath(path)

bad_path = os.path.join(os.path.dirname(__file__), "..", "shoplink.txt")
bad_path = os.path.abspath(bad_path)

def test_reader_reads_json():
    reader = Reader(path, format="json")
    rows = list(reader.read())

    assert len(rows) == 10
    assert rows[1]["order_id"] == "ORD002"
    assert "timestamp" in rows[1]

def test_reader_raises_for_unsupported_format():
    reader = Reader(bad_path, format="txt")
    with pytest.raises(ValueError) as e:
        list(reader.read())
    assert "Unsupported format" in str(e.value)