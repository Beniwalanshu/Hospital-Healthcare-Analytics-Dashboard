# 🏥 Hospital & Healthcare Analytics Dashboard (Power BI)

An end-to-end **Power BI Healthcare Operations & Financial Analytics solution** evaluating patient admissions, department revenue, Average Length of Stay (ALOS), emergency wait times, 30-day readmission risk, and insurance vs. out-of-pocket billing across 2,800 hospital visits in India.

![Dashboard Preview](images/dashboard_preview.png)

---

## 🎯 Business & Clinical Objectives
1. **Department & Hospital Revenue:** Track Total Hospital Billing (₹ Lakhs), Treatment Costs, and Operating Margin % across specialties (`Cardiology`, `Oncology`, `Neurology`, `Orthopedics`, `General Medicine`, `Pediatrics`).
2. **Bed & Stay Efficiency (ALOS):** Monitor inpatient Average Length of Stay (days) and emergency triage response times (minutes).
3. **Clinical Quality & Readmission Risk:** Measure 30-day readmission rates by specialty and correlate patient satisfaction scores with wait times.
4. **Payer Mix & Insurance Utilization:** Analyze revenue split across `Health Insurance (TPA)`, `Self-Pay (UPI/Card)`, `CGHS / Govt Scheme`, and `Corporate Cashless`.

---

## 📊 Key KPIs & DAX Measures Implemented
- **Total Patient Visits & Unique Patients:** Tracks outpatient (OPD) vs. inpatient admission volume.
- **Average Length of Stay (ALOS):** Mean inpatient hospital stay in days (excluding 0-day OPD visits).
- **30-Day Readmission Rate %:** `DIVIDE([Readmitted Patients], [Inpatient Admissions], 0)`
- **Operating Margin %:** `DIVIDE([Net Operating Margin], [Total Hospital Revenue], 0)`
- **Insurance Coverage Share %:** Proportion of total hospital billing settled via TPA/cashless schemes.
- **Avg ER Wait Time (Mins):** Triage turnaround benchmark for emergency admissions.

---

## 🔍 Key Insights Discovered
- **Specialty Revenue Drivers:** **Oncology**, **Cardiology**, and **Neurology** generate the highest per-patient billing and net operating margins due to specialized procedures and longer inpatient stays.
- **Operational Bottlenecks:** Wait times exceeding 50 minutes in OPD/planned admissions noticeably reduce patient satisfaction ratings, whereas Emergency triage averages ~16 minutes.
- **Payer Mix:** Over **65% of inpatient billing** is settled via TPA Health Insurance, Corporate Cashless, or CGHS schemes.

---

## 🛠️ Tools & Tech Stack
- **BI & Visualization:** Microsoft Power BI Desktop, DAX, Power Query
- **Data Engineering & Preview:** Python (`pandas`, `numpy`, `matplotlib`)
- **Dataset:** 2,800 structured Indian hospital records (`data/hospital_healthcare_data.csv`)

---

## 📂 Repository Structure
- `data/hospital_healthcare_data.csv` — Cleaned clinical & billing dataset
- `dax/dax_measures.dax` — Custom DAX measures for ALOS, Readmission %, and Operating Margin
- `scripts/generate_data_and_preview.py` — Reproducible data & chart generator
- `images/dashboard_preview.png` — Visual preview of department revenue & admission mix

---

## 👤 Author
**Ashwarya Kumar**  
Aspiring Data Analyst | Python • SQL • Power BI • Excel  
[GitHub Profile](https://github.com/Beniwalanshu)