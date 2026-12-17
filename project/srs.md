# Software Requirements Specification (SRS)
## Web-Based Mini-Mart Retail Management System

### 1. Purpose and Scope
This document describes the requirements for a web-based retail management system for a local mini-mart. The system supports daily sales recording, customer credit (*utang*) tracking, inventory and expiration date monitoring, and staff attendance and cash advance (*vale*) records.

### 2. Stakeholders and Users
- **Store Owner / Manager:** Reviews daily sales summaries, monitors stock and expiry alerts, manages *utang* balances, and approves attendance and *vale* deductions.
- **Store Staff / Cashier:** Records sales and *utang* entries, checks item availability, and logs attendance.

### 3. Functional Requirements
- **REQ-01 (Sales Recording):** Allow staff to record items sold, quantities, and payment type (cash or *utang*), and automatically compute totals and change.
- **REQ-02 (Inventory & Stock Tracking):** Track current stock counts per product and flag items that reach low-stock levels.
- **REQ-03 (Expiration Monitoring):** Store product expiration dates and highlight items nearing expiration ahead of time.
- **REQ-04 (Customer Credit / *Utang*):** Record credit purchases and partial or full payments per customer, showing each customer's remaining balance.
- **REQ-05 (Staff Attendance & *Vale*):** Track staff attendance logs and cash advances (*vale*) so payroll calculations are clear and organized.
- **REQ-06 (Daily Summary Report):** Display a clear end-of-day summary separating cash sales, *utang* recorded, and payments collected.

### 4. Nonfunctional Requirements (NFRs)
- **Usability:** The interface must use clear labels and simple forms that store staff can use with minimal training.
- **Performance:** Common actions such as searching a product, recording a sale, or opening a daily summary should load quickly on a standard connection.
- **Security & Access Control:** Sensitive records such as staff pay and management settings should be restricted to authorized manager access, and test data should be used during development.
- **Compatibility:** The web interface should be usable on standard desktop/laptop browsers and adaptable to smaller screens.

### 5. Traceability Matrix

| Requirement ID | Beneficiary Need / Problem Addressed | Target Module |
| :--- | :--- | :--- |
| REQ-01 | Fast, accurate daily sales and checkout entries | Sales & Checkout |
| REQ-02 | Avoid running out of fast-moving items unnoticed | Inventory Management |
| REQ-03 | Reduce losses from expired goods | Expiry Alert Module |
| REQ-04 | Clear tracking of *utang* balances and repayments | Customer Credit (*Utang*) |
| REQ-05 | Accurate attendance and *vale* records for payday | Staff & Payroll Notes |
| REQ-06 | Faster end-of-day closing and cash vs. *utang* clarity | Daily Reports |

### 6. Beneficiary Review and Feedback Log

| Requirement ID | Beneficiary's Comment | Change Made |
| :--- | :--- | :--- |
| REQ-03 | `"I'd like to see items nearing expiration about one to two weeks ahead so we can move them first."` | `Updated REQ-03 to highlight items approaching expiration within a set warning window (such as 7–14 days).` |
| REQ-04 | `"Customers often pay only part of what they owe, so I need to see the remaining balance clearly."` | `Clarified REQ-04 to support partial payments and show each customer's remaining utang balance.` |
| REQ-05 | `"Each vale needs a date and amount so there's no confusion when computing pay."` | `Updated REQ-05 to log the date and amount of each vale and reflect deductions clearly in payroll notes.` |
| REQ-06 | `"It helps if cash on hand is separate from utang when closing out at the end of the day."` | `Confirmed REQ-06 separates cash sales, utang recorded, and utang payments collected in the daily summary.` |
