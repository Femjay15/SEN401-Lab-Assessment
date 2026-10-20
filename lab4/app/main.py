from fastapi import FastAPI
from typing import List, Dict, Any
from app.models import InventoryItem
from app.controllers import InventoryController
from app.utils import get_highest_stock, get_lowest_stock

app = FastAPI(
    title="SEN 401 Re-Engineered Inventory Framework API Service Platform Engine",
    version="2.0.0"
)

controller = InventoryController()

@app.get("/api/inventory", response_model=List[InventoryItem])
def get_inventory_records():
    return controller.fetch_all()

@app.post("/api/inventory")
def append_inventory_item(item: InventoryItem):
    controller.commit_entry(item)
    return {"status": "Success", "message": "Element committed down to runtime storage array"}

@app.get("/api/inventory/analytics", response_model=Dict[str, Any])
def extract_system_analytics():
    items = controller.fetch_all()
    total_val = controller.process_total_valuation()
    
    high = get_highest_stock(items)
    low = get_lowest_stock(items)
    
    return {
        "total_portfolio_valuation": total_val,
        "highest_volumetric_concentration": high.item_name if high else None,
        "lowest_volumetric_concentration": low.item_name if low else None
    }
