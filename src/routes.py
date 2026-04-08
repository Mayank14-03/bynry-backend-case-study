from flask import jsonify
from datetime import datetime, timedelta

def register_routes(app):

    @app.route('/')
    def home():
        return {"message": "Bynry Backend Case Study API"}

    @app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
    def low_stock_alerts(company_id):

        # 🔴 Dummy response (since DB not fully implemented)
        return jsonify({
            "alerts": [
                {
                    "product_id": 1,
                    "product_name": "Sample Product",
                    "sku": "SKU-001",
                    "warehouse_id": 101,
                    "warehouse_name": "Main Warehouse",
                    "current_stock": 5,
                    "threshold": 20,
                    "days_until_stockout": 10,
                    "supplier": {
                        "id": 201,
                        "name": "Sample Supplier",
                        "contact_email": "supplier@example.com"
                    }
                }
            ],
            "total_alerts": 1
        })