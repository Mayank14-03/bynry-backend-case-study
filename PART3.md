# Part 3: Low Stock Alerts API

## 🧠 Overview
The goal is to implement an API endpoint that identifies products with low stock levels across warehouses for a company, considering business rules such as recent sales activity and dynamic thresholds.

---

## 📌 Endpoint


---

## 📌 Assumptions

- "Recent sales activity" = last 30 days  
- Each product has a `low_stock_threshold` field  
- A product can have multiple suppliers, but we return the primary one  
- Inventory is tracked per warehouse  
- Days until stockout is calculated using average daily sales  

---

## ⚙️ Approach

1. Fetch all inventory records for the given company  
2. Join with Product and Warehouse tables  
3. For each product:
   - Calculate total sales in last 30 days  
   - Compute average daily sales  
   - Estimate days until stockout  
4. Compare inventory with threshold  
5. Fetch supplier details  
6. Return structured response  

---

## 🧾 Implementation (Flask)

```python
from flask import jsonify
from datetime import datetime, timedelta
from sqlalchemy import func

@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def get_low_stock_alerts(company_id):

    alerts = []

    # Define recent time window
    recent_days = 30
    since_date = datetime.utcnow() - timedelta(days=recent_days)

    # Fetch inventory with product and warehouse details
    records = db.session.query(Inventory, Product, Warehouse)\
        .join(Product, Inventory.product_id == Product.id)\
        .join(Warehouse, Inventory.warehouse_id == Warehouse.id)\
        .filter(Warehouse.company_id == company_id)\
        .all()

    for inventory, product, warehouse in records:

        # Calculate total sales in recent period
        total_sales = db.session.query(func.sum(Sales.quantity))\
            .filter(
                Sales.product_id == product.id,
                Sales.warehouse_id == warehouse.id,
                Sales.created_at >= since_date
            ).scalar() or 0

        # Skip products with no recent sales
        if total_sales == 0:
            continue

        # Calculate average daily sales
        avg_daily_sales = total_sales / recent_days

        # Avoid division by zero
        if avg_daily_sales == 0:
            continue

        # Calculate days until stockout
        days_until_stockout = int(inventory.quantity / avg_daily_sales)

        # Get threshold (default = 10)
        threshold = product.low_stock_threshold or 10

        # Check low stock condition
        if inventory.quantity < threshold:

            # Fetch supplier (assuming primary supplier)
            supplier = db.session.query(Supplier)\
                .join(ProductSupplier)\
                .filter(ProductSupplier.product_id == product.id)\
                .first()

            alerts.append({
                "product_id": product.id,
                "product_name": product.name,
                "sku": product.sku,
                "warehouse_id": warehouse.id,
                "warehouse_name": warehouse.name,
                "current_stock": inventory.quantity,
                "threshold": threshold,
                "days_until_stockout": days_until_stockout,
                "supplier": {
                    "id": supplier.id if supplier else None,
                    "name": supplier.name if supplier else None,
                    "contact_email": supplier.contact_email if supplier else None
                }
            })

    return jsonify({
        "alerts": alerts,
        "total_alerts": len(alerts)
    }), 200

## 🧪 Testing
The API was tested locally using a Flask server and returned correct JSON responses.