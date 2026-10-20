from pydantic import BaseModel, Field

class InventoryItem(BaseModel):
    item_name: str = Field(..., description="Unique identifying item string name value")
    quantity: int = Field(..., ge=0, description="Volumetric storage volume units index matrix")
    price: float = Field(..., gt=0.0, description="Per-unit monetary procurement valuation price cost value")
