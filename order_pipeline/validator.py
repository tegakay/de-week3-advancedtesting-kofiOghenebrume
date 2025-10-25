from typing import List, Dict, Any, Optional, Iterable
# from product import ProductEntry
from order_pipeline.product import ProductEntry
import logging
#required = order_id,timestamp,item,quantity,price,payment_status,total
#quantity price and total must be numbers and positive
#skip rows with missing fields or wrong types
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")
import re


class Validator:
    REQUIRED = ["order_id", "timestamp", "item", "quantity", "price", "payment_status","total"]

    def __init__(self,order_id: str = 'item', timestamp: str ='2025-0-12', item: str ='book',
                 quantity: int = 0, price: float = 10, payment_status: str = 'paid', total: float = 0):
        self.order_id = order_id
        self.timestamp = timestamp
        self.item = item
        self.quantity = quantity
        self.price = price
        self.payment_status = payment_status
        self.total = total



    def _to_number(self, v: Any) -> Optional[float]:
        if v is None or v == "":
            return None
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return float(v)
        if isinstance(v, str):
            try:
                return float(v)
            except ValueError:
                return None
        return None
    
    def _remove_first_char_if_not_digit(self,s):
        if s is None or isinstance(s, (int, float)):  
            return s
        if s[0] in ['+','-'] and len(s) > 1:
            return None
        return re.sub(r'^[^\d]*', '', s)
        # first_char = s[0]
        # if not first_char.isdigit():
        #     return s[1:]  
        # else:
        #     return s

    def validate_one(self, row: Dict[str, Any]) -> Optional[ProductEntry]:
        if not isinstance(row, dict):
            logger.debug("Row is not a dict, skipping: %s", row)
            return None

        for field in self.REQUIRED:
            if field not in row:
                logger.debug("Missing field %s in %s", field, row)
                return None


        quantity = self._to_number(row.get("quantity"))
        price = self._to_number(self._remove_first_char_if_not_digit(row.get("price"))) 
        total = self._to_number(self._remove_first_char_if_not_digit(row.get("total")))  
        order_id = row.get("order_id")
        timestamp = row.get("timestamp")
        item = row.get("item")
        payment_status = row.get("payment_status")

        if quantity is None or price is None or total is None:
            logger.info("Invalid number in row: %s", row)
            return None

        if quantity < 0 or price < 0 or total < 0:
            logger.info("Negative value in row: %s", row)
            return None

        

        # return {
        #     "order_id": order_id,
        #     "timestamp": timestamp,
        #     "item": item,
        #     "quantity": quantity,
        #     "price": price,
        #     "payment_status": payment_status,
        #     "total": total
        # }

        return ProductEntry(
            order_id=str(order_id),
            timestamp=str(timestamp),
            item=str(item),
            quantity=int(quantity),
            price=float(price),
            payment_status=str(payment_status),
            total=float(total)
        )

    def validate(self, rows: Iterable[Dict[str, Any]]) -> List[ProductEntry]:
        out = []
        for r in rows:
            # print(f'reckless validate row: {r}')
            rec = self.validate_one(r)
            if rec:
                out.append(rec)
        return out
