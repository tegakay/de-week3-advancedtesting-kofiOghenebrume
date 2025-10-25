from typing import List, Dict, Any, Optional, Iterable
import csv
import json 
class Exporter:
    def __init__(self, out_path: str):
        self.out_path = out_path

    def export_agg(self, aggregates: List[Dict[str, Any]]) -> None:
        if not aggregates:
            with open(self.out_path, "w", newline="", encoding="utf-8") as f:
                json.dump({}, self.out_path)
                # writer = csv.writer(f)
                # writer.writerow(["order_id", "timestamp", "item", "quantity", "price", "payment_status","total"])
                # writer.writerow(["total_revenue", "average_revenue", "total_paid", "total_pending", "total_refunded"])
            return

        # fieldnames = ["total_revenue", "average_revenue", "total_paid", "total_pending", "total_refunded"]
        with open(self.out_path, "w", newline="", encoding="utf-8") as f:
            json.dump(aggregates, f)
          

