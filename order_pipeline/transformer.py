from typing import List, Dict, Any, Optional, Iterable
from order_pipeline.product import ProductEntry
import logging
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")

class Transformer:

    def __init__(self, dt=[]):
        self.dt = dt

    @staticmethod
    def _normalize_payment_status(ft: str) -> str:
        return ft.lower().strip()

    @staticmethod
    def _get_total(qty: float,price:float) -> float:
        return qty * price

    def transform(self, records: List[ProductEntry]) -> List[Dict[str, Any]]:

        
        out = []
        for r in records:
            logger.info("validating entry %s", r)
            out.append({
                "order_id": self._normalize_payment_status(r.order_id),
                "timestamp": r.timestamp,
                "item": self._normalize_payment_status(r.item),
                "quantity": r.quantity,
                "price": round(r.price, 2),
                "payment_status": self._normalize_payment_status(r.payment_status),
                "total": self._get_total(r.quantity,r.price)
            })
        return out
