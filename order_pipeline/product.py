from dataclasses import dataclass, asdict
from typing import  Dict, Any

@dataclass
class ProductEntry:
    order_id: str
    timestamp: str
    item: str
    quantity: int
    price: float
    payment_status: str
    total: float

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)