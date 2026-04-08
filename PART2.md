# Part 2: Database Design

## 🧠 Overview
The goal is to design a scalable and flexible database schema for an inventory management system that supports multiple companies, warehouses, products, suppliers, and advanced features like bundles and inventory tracking.

---

## 🏗️ Schema Design (SQL)

### Company Table
```sql
CREATE TABLE Company (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);


CREATE TABLE Warehouse (
    id SERIAL PRIMARY KEY,
    company_id INT REFERENCES Company(id),
    name VARCHAR(255) NOT NULL,
    location VARCHAR(255)
);


CREATE TABLE Product (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    sku VARCHAR(100) UNIQUE NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    product_type VARCHAR(50),
    low_stock_threshold INT DEFAULT 10
);


CREATE TABLE Inventory (
    id SERIAL PRIMARY KEY,
    product_id INT REFERENCES Product(id),
    warehouse_id INT REFERENCES Warehouse(id),
    quantity INT NOT NULL DEFAULT 0,
    UNIQUE(product_id, warehouse_id)
);


CREATE TABLE Supplier (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    contact_email VARCHAR(255)
);


CREATE TABLE ProductSupplier (
    product_id INT REFERENCES Product(id),
    supplier_id INT REFERENCES Supplier(id),
    PRIMARY KEY (product_id, supplier_id)
);


CREATE TABLE InventoryLog (
    id SERIAL PRIMARY KEY,
    product_id INT,
    warehouse_id INT,
    change INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE Bundle (
    id SERIAL PRIMARY KEY,
    product_id INT REFERENCES Product(id)
);


CREATE TABLE BundleItems (
    bundle_id INT REFERENCES Bundle(id),
    child_product_id INT REFERENCES Product(id),
    quantity INT NOT NULL,
    PRIMARY KEY (bundle_id, child_product_id)
);


CREATE TABLE Sales (
    id SERIAL PRIMARY KEY,
    product_id INT,
    warehouse_id INT,
    quantity INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);