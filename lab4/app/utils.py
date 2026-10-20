from typing import List, Union
from app.models import InventoryItem

def get_highest_stock(items: List[InventoryItem]) -> Union[InventoryItem, None]:
    if not items: return None
    return max(items, key=lambda x: x.quantity)

def get_lowest_stock(items: List[InventoryItem]) -> Union[InventoryItem, None]:
    if not items: return None
    return min(items, key=lambda x: x.quantity)
