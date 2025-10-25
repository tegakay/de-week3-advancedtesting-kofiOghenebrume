import logging
from typing import List, Dict, Any, Optional, Iterable

class Analyzer:
    def get_summary(self, transformed: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        # print(f'data to tranform {transformed}')
        total_revenue = 0
        average_revenue = 0
        total_paid = 0
        total_pending = 0
        total_refunded = 0
        paid_list = []
        for r in transformed:
            print(f'reckless analyze row: {r}')
            if r.get('payment_status') == "paid":
                total_revenue += r['total']
                total_paid += 1
                paid_list.append(r)

            elif r.get('payment_status') == "pending":
                total_pending += 1
            elif r.get('payment_status') == "refunded":
                total_refunded += 1
        
        average_revenue = round(total_revenue / len(paid_list), 2) if paid_list else 0

        analyzed_info ={
            "total_revenue": total_revenue,
            "average_revenue": average_revenue,
            "total_paid": total_paid,
            "total_pending": total_pending,
            "total_refunded": total_refunded
        }
        return analyzed_info
        
       