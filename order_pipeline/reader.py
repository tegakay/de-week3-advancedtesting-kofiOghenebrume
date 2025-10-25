from typing import List, Dict, Any, Optional, Iterable
import json
import  os
path = os.path.join(os.path.dirname(__file__), "..", "shoplink.json")
path = os.path.abspath(path)

class Reader:

    def __init__(self, path: str, format: str = "json"):
        self.path = path
        self.format = format

    def read(self) -> Iterable[Dict[str, Any]]:
        if self.format == "json":
            with open(self.path, "r", encoding="utf-8") as f:
                 data = json.load(f)
                 for item in data:
                     yield item
        else:
            raise ValueError("Unsupported format: " + str(self.format))


# reader = Reader(path, format="json")
# rows = reader.read()
# for row in rows:
#     print(row)