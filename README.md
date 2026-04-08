## 🧪 Status
✔ API tested locally  
✔ Endpoints working  
✔ Ready for review  

# 🚀 Bynry Backend Case Study - Mayank Korde

## 🔗 Repository Link
https://github.com/Mayank14-03/bynry-backend-case-study

---

## 🧠 Overview

This repository contains my solution to the Backend Engineering Intern case study for Bynry.

The case study is based on building core backend components for **StockFlow**, a B2B SaaS inventory management platform used by businesses to manage products, warehouses, inventory, and supplier relationships.

This submission focuses on demonstrating:
- Strong backend engineering fundamentals  
- Clean and scalable system design  
- Real-world problem-solving approach  

---

## ⚙️ Tech Stack

- Python  
- Flask  
- SQLAlchemy (ORM)  
- PostgreSQL (assumed)  
- REST API Design  

---

## 📂 Project Structure

bynry-backend-case-study/
│
├── README.md
├── PART1.md # Code Review & Debugging
├── PART2.md # Database Design
├── PART3.md # API Implementation
│
├── src/
│ ├── app.py # Flask app entry point
│ ├── models.py # Database schema (simplified)
│ ├── routes.py # API endpoints
│
├── requirements.txt
├── .env.example


---

## 🧪 Case Study Breakdown

### 🔹 Part 1: Code Review & Debugging
- Identified critical issues in the given API implementation  
- Added input validation and error handling  
- Implemented transaction management for consistency  
- Fixed data modeling issues for scalability  

👉 **Focus:** Reliability, correctness, and production-readiness  

---

### 🔹 Part 2: Database Design
- Designed a normalized and scalable schema supporting:
  - Multi-warehouse inventory  
  - Supplier-product relationships  
  - Inventory tracking (audit logs)  
  - Product bundles  
- Added constraints and indexing strategies  
- Identified missing product requirements  

👉 **Focus:** Scalability, flexibility, and data integrity  

---

### 🔹 Part 3: Low Stock Alerts API

**Endpoint:**

GET /api/companies/{company_id}/alerts/low-stock


**Features:**
- Multi-warehouse stock tracking  
- Low stock detection using dynamic thresholds  
- Recent sales-based filtering  
- Stockout prediction logic  
- Supplier information for reordering  

👉 **Focus:** Business logic and real-world backend design  

---

## 💡 Key Highlights

- ✅ Transaction-safe database operations  
- ✅ Clean and modular backend structure  
- ✅ Real-world edge case handling  
- ✅ Scalable multi-warehouse architecture  
- ✅ Performance-aware design (indexing & queries)  
- ✅ Business-oriented thinking (alerts, suppliers, demand)  

---

## ⚠️ Assumptions

- Recent sales window = **30 days**  
- Each product has a default low-stock threshold  
- A product can have multiple suppliers  
- Inventory is tracked per warehouse  
- Sales data is available for demand calculation  

---

## 🚀 Future Improvements

- Authentication & Authorization (JWT)  
- Caching using Redis  
- Background jobs (Celery) for alert processing  
- Pagination & filtering for APIs  
- Microservices architecture  
- Real-time alerts (WebSockets)  
- AI-based demand forecasting  

---

## ▶️ How to Run (Optional)

```bash
# Clone repository
git clone https://github.com/Mayank14-03/bynry-backend-case-study.git

# Navigate into project
cd bynry-backend-case-study

# Install dependencies
pip install -r requirements.txt

# Run application
python src/app.py

🙌 Author

Mayank Korde
Aspiring Backend / DevOps Engineer