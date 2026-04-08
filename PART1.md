# Part 1: Code Review & Debugging

## 🧠 Overview
The given API endpoint is responsible for creating a new product and initializing its inventory. While the code compiles, it contains several critical issues related to data integrity, scalability, and production reliability.

---

## ❌ Issues Identified

### 1. No Input Validation
**Explanation:**  
The API directly accesses fields like `data['name']`, `data['sku']`, etc. without validating if they exist.

**Impact:**  
- Application may crash with `KeyError` if fields are missing  
- Allows invalid or malformed data into the system  

---

### 2. No Transaction Management
**Explanation:**  
The product and inventory are created using two separate database commits.

**Impact:**  
- If product creation succeeds but inventory creation fails → inconsistent database state  
- Leads to orphan records and incorrect inventory tracking  

---

### 3. SKU Uniqueness Not Enforced
**Explanation:**  
There is no validation to ensure SKU is unique.

**Impact:**  
- Duplicate SKUs can cause confusion in tracking and reporting  
- Breaks core business logic  

---

### 4. Incorrect Data Modeling (Product tied to Warehouse)
**Explanation:**  
The product is directly associated with a `warehouse_id`, but products should exist independently and be mapped to multiple warehouses via inventory.

**Impact:**  
- Prevents multi-warehouse support  
- Limits scalability of the system  

---

### 5. No Error Handling
**Explanation:**  
The code does not handle exceptions such as database failures.

**Impact:**  
- Server crashes on failure  
- Poor user experience and unreliable API  

---

### 6. Price Not Validated
**Explanation:**  
Price is directly accepted without validation or type conversion.

**Impact:**  
- Invalid values (negative or non-numeric) can be stored  
- Financial inconsistencies  

---

### 7. No Handling for Optional Fields
**Explanation:**  
The code assumes all fields are always present.

**Impact:**  
- API breaks if optional fields are missing  

---

### 8. No Check for Duplicate Inventory Records
**Explanation:**  
The system does not prevent multiple inventory entries for the same product and warehouse.

**Impact:**  
- Duplicate records lead to incorrect stock calculations  

---

---

## ✅ Corrected Implementation

```python
from flask import request, jsonify
from sqlalchemy.exc import IntegrityError
from decimal import Decimal

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.get_json()

    # 🔍 Validate required fields
    required_fields = ['name', 'sku', 'price']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"{field} is required"}), 400

    # 🔍 Validate price
    try:
        price = Decimal(str(data['price']))
        if price < 0:
            return jsonify({"error": "Price cannot be negative"}), 400
    except:
        return jsonify({"error": "Invalid price format"}), 400

    try:
        # 🔒 Use transaction to ensure atomicity
        with db.session.begin():

            # Check SKU uniqueness
            existing_product = Product.query.filter_by(sku=data['sku']).first()
            if existing_product:
                return jsonify({"error": "SKU must be unique"}), 400

            # Create product (independent of warehouse)
            product = Product(
                name=data['name'],
                sku=data['sku'],
                price=price
            )
            db.session.add(product)
            db.session.flush()  # Get product.id without committing

            # Optional inventory creation
            if 'warehouse_id' in data and 'initial_quantity' in data:

                # Prevent duplicate inventory entry
                existing_inventory = Inventory.query.filter_by(
                    product_id=product.id,
                    warehouse_id=data['warehouse_id']
                ).first()

                if existing_inventory:
                    return jsonify({"error": "Inventory already exists for this product in the warehouse"}), 400

                inventory = Inventory(
                    product_id=product.id,
                    warehouse_id=data['warehouse_id'],
                    quantity=data['initial_quantity']
                )
                db.session.add(inventory)

        return jsonify({
            "message": "Product created successfully",
            "product_id": product.id
        }), 201

    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Database integrity error"}), 400

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500