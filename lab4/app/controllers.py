from typing import List
from app.models import InventoryItem

class InventoryController:
    def __init__(self):
        self._database: List[InventoryItem] = [
            InventoryItem(item_name="Enterprise Server Unit", quantity=12, price=12500.00),
            InventoryItem(item_name="Edge Routing Appliance", quantity=45, price=1850.50),
            InventoryItem(item_name="Developer Workstation", quantity=8, price=3200.00),
            InventoryItem(item_name="Managed POE Switch 24P", quantity=0, price=650.00)
        ]

    def fetch_all(self) -> List[InventoryItem]:
        return self._database

    def commit_entry(self, item: InventoryItem) -> None:
        self._database.append(item)

    def process_total_valuation(self) -> float:
        return sum(item.quantity * item.price for item in self._database)
