def highest_stock_item(items):
    """Identifies the inventory item with the highest quantity."""
    if not items: return None
    return max(items, key=lambda x: x["quantity"])

def lowest_stock_item(items):
    """Identifies the inventory item with the lowest quantity."""
    if not items: return None
    return min(items, key=lambda x: x["quantity"])
