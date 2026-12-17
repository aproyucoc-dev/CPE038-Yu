# Software Requirements Specification (SRS)
**Project Title:** Web-Based Sales, Inventory, Credit, and Staff Management System  
**Course:** CPE 038: Software Design  
**Repository:** `CPE038-Yu`  
**Status:** Draft (For Beneficiary Review & Peer Check)

---

## Part A: Grouped Needs from Observation & Interview Notes

| User | Task | Need or Rule from the Notes | Type (F/N) | Source |
| :--- | :--- | :--- | :---: | :--- |
| Store Staff | Daily Sales | Compute sale total and change accurately and save sales during busy shifts | F | Observation & Interview |
| Store Staff | Inventory | Automatically lower product stock counts after a sale is saved | F | Observation & Interview |
| Manager | Inventory & Expiry | View remaining stock counts and get alerts for low-stock and near-expiry items | F | Observation & Interview |
| Store Staff / Manager | Customer Credit (*Utang*) | Record credit sales and partial payments with automatic balance updates | F | Observation & Interview |
| Manager | Daily Sales Summary | View automatic daily sales totals at closing time instead of manual tallying | F | Observation & Interview |
| Store Staff | Staff Attendance | Log work attendance during shifts | F | Observation & Interview |
| Manager | Staff Payroll | Compute staff pay with absences and cash advances (*vale*) subtracted | F | Interview |
| Manager / Staff | Access Control | Separate login access for Manager (full edit/reports/pay) and Staff (sales/credit/attendance) | N | Interview |
| Manager / Staff | Audit Trail | Record which user created or updated sales, stock, or credit entries | N | Interview |
| Store Staff | Speed & Usability | Use a simple, easy-to-read browser screen on existing store devices and Wi-Fi | N | Observation & Interview |

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) defines the functional and nonfunctional requirements for a web-based retail management system for a local mini-mart. It translates findings from on-site observation and interviews into clear requirements to guide development, testing, and beneficiary review.

### 1.2 Scope
The system covers three connected sub-systems accessible through a standard web browser:
* **Sales and Credit (*Utang*) Sub-System:** Daily sales entry, automatic totals/change, daily sales summary, and customer credit (*utang*) balances and partial payments.
* **Inventory and Expiration Sub-System:** Product and price management, stock-in updates, automatic stock deduction on sales, and low-stock and near-expiry alerts.
* **Staff Attendance, Pay, and Access Sub-System:** Role-based login (Operations Manager vs. Store Staff), attendance logging, cash advance (*vale*) and pay computation, and basic activity logs.

Out of scope for this initial system: special hardware (such as barcode scanners, receipt printers, or biometric scanners), tax filing modules, and full accounting suites.

### 1.3 Beneficiary
* **Beneficiary Type:** Local retail mini-mart with a physical store space, shifting staff, and a Store Owner / Operations Manager.
* **Note on Data Privacy:** Only test data is used in this repository during laboratory work; no real personal data is stored here.

### 1.4 Definitions, Acronyms, and Abbreviations
* **SRS:** Software Requirements Specification
* **Utang:** Customer credit / buy-now-pay-later balance tracked by the store
* **Vale:** Cash advance taken by staff before payday
* **POS:** Point-of-Sale / daily sales checkout entry
* **F / N / NFR:** Functional requirement / Nonfunctional requirement
* **AC:** Acceptance Criteria

---

## 2. Overall Description

### 2.1 User Characteristics
* **Store Owner / Operations Manager:** Manages products, prices, stock adjustments, low-stock/expiry alerts, daily sales summaries, staff attendance/vale/payroll, and activity logs.
* **Store Staff:** Records daily sales, checks item prices and stock availability, records *utang* sales and payments, and logs their own attendance during shifts.

### 2.2 Operating Environment
* Runs on a standard web browser (such as Chrome or Edge) on the store's existing laptop, desktop computer, or smartphone over local Wi-Fi or internet connection.
* Uses a web application backend with a shared database (planned web/database stack: PHP and MySQL with HTML/CSS/JavaScript).

### 2.3 Assumptions
* *(Assumption to confirm with beneficiary)* The store will keep at least one working browser-capable device and active Wi-Fi during operating hours.
* *(Assumption to confirm with beneficiary)* Staff will record sales, *utang*, and attendance consistently during their shifts rather than waiting days to enter them.
* *(Assumption to confirm with beneficiary)* Daily wage rates and *vale* deductions follow simple store rules set by the Operations Manager.

### 2.4 Constraints
* **Economic Constraint:** Must run on existing store devices and standard web tools with no required extra hardware purchase.
* **Technical Constraint:** Must work smoothly in a browser without requiring heavy client-side installations.
* **Ethical & Legal Constraint:** Must follow laboratory rules (test data only, no real personal data in lab files, and proper disclosure of AI assistance where applicable).
* **Schedule Constraint:** Must be scoped realistically for a student software design and development timeline.

---

## 3. System Features and User Stories (Functional Requirements)

### REQ-01: Record Cash Sale
* **User Story:** As a **Store Staff**, I want to **select sold items, enter cash received, and save the sale**, so that **the system computes the total and change automatically**.
* **Acceptance Criteria:**
  * **Given** a staff member is logged in and adds valid items with quantities greater than zero, **When** they enter a cash amount equal to or greater than the total, **Then** the system displays the exact change and saves the sale record.
  * **Error Case:** **Given** the sale total is ₱150.00, **When** the staff enters ₱100.00 cash and tries to save a cash sale, **Then** the system blocks saving and displays an error message stating that cash received is less than the total.

### REQ-02: Automatic Stock Deduction on Sale
* **User Story:** As an **Operations Manager**, I want **product stock quantities to decrease automatically when a sale is saved**, so that **stock counts stay accurate across shifting staff**.
* **Acceptance Criteria:**
  * **Given** a product has 20 units in stock, **When** a sale of 3 units is saved, **Then** the product's remaining stock updates to 17 units.
  * **Error Case:** **Given** a product has only 2 units in stock, **When** a user tries to sell 5 units, **Then** the system warns about insufficient stock and prevents negative stock unless explicitly allowed by the manager.

### REQ-03: Low-Stock and Near-Expiry Alerts
* **User Story:** As an **Operations Manager**, I want **to see items that are low on stock or close to expiring**, so that **we can reorder fast-moving goods and avoid losses from expired items**.
* **Acceptance Criteria:**
  * **Given** products have set low-stock thresholds and expiration dates, **When** the manager opens the dashboard or inventory screen, **Then** items at/below the low-stock threshold or within the near-expiry window are highlighted or listed.
  * **Error Case:** **Given** no items meet the low-stock or near-expiry condition, **When** the manager views the alerts section, **Then** the system displays a clear "No alerts at this time" message without errors.

### REQ-04: Add and Update Products, Prices, and Expiry Dates
* **User Story:** As an **Operations Manager**, I want **to add new items and update prices, stock deliveries, and expiration dates**, so that **the store catalog stays up to date**.
* **Acceptance Criteria:**
  * **Given** an Operations Manager is logged in, **When** they submit valid product details (name, price, quantity, expiration date), **Then** the product is saved and appears in the inventory and sales list.
  * **Error Case:** **Given** a user submits a product with a blank name or negative price, **When** they click save, **Then** the system rejects the entry and highlights the invalid field.

### REQ-05: Record Customer Credit (*Utang*)
* **User Story:** As a **Store Staff**, I want **to record a customer's *utang* purchase and update their balance**, so that **credit records are clear and do not slow down the line**.
* **Acceptance Criteria:**
  * **Given** a staff member selects "Credit (*Utang*)" and chooses or enters a customer record, **When** the *utang* sale is saved, **Then** the customer's total credit balance increases by the sale amount.
  * **Error Case:** **Given** "Credit (*Utang*)" is selected, **When** the staff leaves the customer name blank, **Then** the system prevents saving and prompts for a customer name.

### REQ-06: Record *Utang* Partial or Full Payment
* **User Story:** As a **Store Staff**, I want **to record a customer's payment toward their *utang***, so that **their remaining balance updates automatically without manual page flipping**.
* **Acceptance Criteria:**
  * **Given** a customer has an remaining *utang* balance of ₱500.00, **When** a payment of ₱200.00 is recorded, **Then** the remaining balance updates to ₱300.00 and the payment is saved.
  * **Error Case:** **Given** a customer has a remaining balance of ₱200.00, **When** someone enters a payment greater than ₱200.00 without overpayment handling, **Then** the system shows a validation warning so balances do not go negative by mistake.

### REQ-07: View Daily Sales Summary
* **User Story:** As an **Operations Manager**, I want **to view the automatic daily sales total**, so that **closing time does not require hours of manual calculator tallying**.
* **Acceptance Criteria:**
  * **Given** cash and/or *utang* sales have been recorded for the day, **When** the manager opens the sales summary for that date, **Then** the system displays the combined daily total accurately.
  * **Error Case:** **Given** no sales have been recorded on a selected date, **When** the manager views that date's summary, **Then** the system shows ₱0.00 with a message indicating no sales found.

### REQ-08: Log Staff Attendance, *Vale*, and Compute Pay
* **User Story:** As an **Operations Manager**, I want **staff attendance, absences, and cash advances (*vale*) tracked so pay can be computed cleanly**, so that **payday math is faster and less error-prone**.
* **Acceptance Criteria:**
  * **Given** a staff member has recorded work days, daily rate, and *vale* amount for a pay period, **When** the manager opens the payroll view, **Then** the system calculates net pay accurately.
  * **Error Case:** **Given** a *vale* or deduction exceeds gross pay for a period, **When** pay is computed, **Then** the system flags the negative net pay for manager review instead of silently miscalculating.

---

## 4. Nonfunctional Requirements (Quality Attributes)

* **NFR-01 (Performance):** Standard pages and item searches must load within **2 seconds** under normal store network conditions. *(Reason: Keeps checkout fast during busy morning and afternoon hours.)*
* **NFR-02 (Security & Access Control):** Staff accounts must be blocked from restricted manager actions (price edits, payroll edits, log deletion), and **5 consecutive failed login attempts** must temporarily lock or delay login attempts. *(Reason: Protects store pricing, pay records, and accountability across shifts.)*
* **NFR-03 (Usability):** A new user with basic browser familiarity must be able to record a sample sale within **30 seconds** after a **10-minute** walkthrough. *(Reason: Ensures easy adoption by shifting store staff.)*
* **NFR-04 (Accessibility & Readability):** Interface body text must be at least **14px** with clear labels and high-contrast buttons/status badges. *(Reason: Makes screens easy to read quickly at the counter.)*
* **NFR-05 (Auditability):** Every sale, stock adjustment, *utang* entry/payment, and attendance/pay edit must record the acting user ID and timestamp. *(Reason: Resolves shift discrepancies clearly.)*

---

## 5. Requirements Traceability Matrix (Initial)

| Requirement ID | Category | Source (Observation / Interview) | Design / Module Link | Implementation / Test Status |
| :--- | :--- | :--- | :--- | :--- |
| `REQ-01` | Functional (Story) | Observation & Interview (Busy sales, manual math) | Sales & Credit Sub-System | Planned (Week 5+) |
| `REQ-02` | Functional (Story) | Observation & Interview (Shifting staff, stock tracking) | Sales $\rightarrow$ Inventory Sub-System | Planned (Week 5+) |
| `REQ-03` | Functional (Story) | Observation & Interview (Stockouts & expired items) | Inventory & Expiry Sub-System | Planned (Week 5+) |
| `REQ-04` | Functional (Story) | Interview (Price & stock management) | Inventory & Expiry Sub-System | Planned (Week 5+) |
| `REQ-05` | Functional (Story) | Observation & Interview (*Utang* notebook delays) | Sales & Credit Sub-System | Planned (Week 5+) |
| `REQ-06` | Functional (Story) | Observation & Interview (Partial *utang* payments) | Sales & Credit Sub-System | Planned (Week 5+) |
| `REQ-07` | Functional (Story) | Observation & Interview (Nightly sales tallying) | Sales & Credit Sub-System | Planned (Week 5+) |
| `REQ-08` | Functional (Story) | Interview (1–2 hr payday & *vale* computation) | Staff, Pay & Access Sub-System | Planned (Week 5+) |
| `NFR-01` | Performance | Observation & Interview (Rush-hour delays) | Web UI & Database Queries | Planned (Week 5+) |
| `NFR-02` | Security / Access | Interview (Manager vs. Staff permissions) | Staff, Pay & Access Sub-System | Planned (Week 5+) |
| `NFR-03` | Usability | Interview (Needs simple, fast screen for staff) | UI Wireframes / Web Frontend | Planned (Week 5+) |
| `NFR-04` | Accessibility | Interview (Easy-to-read screen during busy hours) | UI Wireframes / CSS Styling | Planned (Week 5+) |
| `NFR-05` | Auditability | Interview (Accountability across shifting staff) | Activity Logs (`ACTIVITY_LOGS`) | Planned (Week 5+) |

---

## Part C: Peer Check Notes & Submission Checklist

* **Peer Partner:** `Jestmae Guias`
* **Peer Comment 1:** `Clear and testable user stories, especially the error cases.`
* **Peer Comment 2:** `Consider specifying the exact number of days for the near-expiry alert in REQ-03.`
* **Beneficiary Review Status:** `[Pending review before Week 5 / Task Sheet 3]`
