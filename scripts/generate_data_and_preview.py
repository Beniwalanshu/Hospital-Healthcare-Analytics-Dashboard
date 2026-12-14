import os
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(202)
random.seed(202)

os.makedirs("data", exist_ok=True)
os.makedirs("images", exist_ok=True)

n_rows = 2800

hospitals = [
    ("Apollo Multispeciality", "Delhi NCR", "North"),
    ("Fortis Memorial", "Gurugram", "North"),
    ("Manipal Hospital", "Bengaluru", "South"),
    ("Kokilaben Dhirubhai Hospital", "Mumbai", "West"),
    ("Medanta The Medicity", "Gurugram", "North"),
    ("Aster CMI Hospital", "Bengaluru", "South"),
    ("Ruby Hall Clinic", "Pune", "West"),
    ("MIOT International", "Chennai", "South"),
]

departments = {
    "Cardiology": (35000, 185000, 4, 9, 0.09),
    "Orthopedics": (28000, 145000, 3, 7, 0.06),
    "Neurology": (40000, 210000, 5, 11, 0.11),
    "General Medicine": (8000, 42000, 2, 5, 0.05),
    "Pediatrics": (7500, 36000, 2, 4, 0.04),
    "Oncology": (55000, 260000, 5, 12, 0.14),
}

admission_types = ["Emergency", "Planned Surgery", "OPD Consultation", "Routine Checkup"]
adm_weights = [0.28, 0.24, 0.34, 0.14]

payment_types = ["Health Insurance (TPA)", "Self-Pay (UPI/Card)", "CGHS / Govt Scheme", "Corporate Cashless"]
pay_weights = [0.42, 0.31, 0.15, 0.12]

genders = ["Male", "Female"]

start_date = pd.to_datetime("2025-01-01")
end_date = pd.to_datetime("2026-11-30")
days_span = (end_date - start_date).days

records = []
for i in range(1, n_rows + 1):
    visit_id = f"HSP-{20260000 + i}"
    patient_id = f"PAT-{3000 + random.randint(1, 1600)}"
    adm_date = start_date + pd.Timedelta(days=random.randint(0, days_span))

    hospital, city, region = random.choice(hospitals)
    dept = random.choices(
        list(departments.keys()),
        weights=[0.22, 0.18, 0.14, 0.24, 0.12, 0.10],
        k=1,
    )[0]
    min_bill, max_bill, min_los, max_los, readm_prob = departments[dept]

    adm_type = random.choices(admission_types, weights=adm_weights, k=1)[0]
    pay_type = random.choices(payment_types, weights=pay_weights, k=1)[0]
    gender = random.choice(genders)

    if dept == "Pediatrics":
        age = random.randint(1, 16)
    else:
        age = int(np.clip(np.random.normal(46, 17), 18, 88))

    if adm_type in ["OPD Consultation", "Routine Checkup"]:
        los_days = 0
        bill_amount = round(random.uniform(1200, 8500), -1)
    else:
        los_days = random.randint(min_los, max_los)
        bill_amount = round(random.uniform(min_bill, max_bill), -2)

    discharge_date = adm_date + pd.Timedelta(days=los_days)
    treatment_cost = round(bill_amount * random.uniform(0.56, 0.68), 2)
    insurance_covered = round(bill_amount * random.uniform(0.70, 0.90), 2) if "Insurance" in pay_type or "Cashless" in pay_type or "CGHS" in pay_type else 0.0
    out_of_pocket = round(bill_amount - insurance_covered, 2)
    net_margin = round(bill_amount - treatment_cost, 2)

    wait_time_mins = random.randint(8, 25) if adm_type == "Emergency" else random.randint(15, 65)
    is_readmitted = "Yes" if (los_days > 0 and random.random() < readm_prob) else "No"
    satisfaction_score = random.choices([1, 2, 3, 4, 5], weights=[0.03, 0.05, 0.14, 0.38, 0.40], k=1)[0]
    if wait_time_mins > 50 or is_readmitted == "Yes":
        satisfaction_score = random.choices([2, 3, 4], weights=[0.30, 0.45, 0.25], k=1)[0]

    records.append([
        visit_id,
        adm_date.strftime("%Y-%m-%d"),
        discharge_date.strftime("%Y-%m-%d"),
        patient_id,
        gender,
        age,
        hospital,
        city,
        region,
        dept,
        adm_type,
        pay_type,
        los_days,
        wait_time_mins,
        bill_amount,
        insurance_covered,
        out_of_pocket,
        treatment_cost,
        net_margin,
        is_readmitted,
        satisfaction_score,
    ])

columns = [
    "Visit_ID", "Admission_Date", "Discharge_Date", "Patient_ID",
    "Gender", "Age", "Hospital_Name", "City", "Region",
    "Department", "Admission_Type", "Billing_Mode",
    "Length_Of_Stay_Days", "Wait_Time_Mins",
    "Total_Bill_INR", "Insurance_Covered_INR", "Out_Of_Pocket_INR",
    "Treatment_Cost_INR", "Hospital_Margin_INR",
    "Readmitted_30D", "Patient_Satisfaction"
]

df = pd.DataFrame(records, columns=columns)
df.to_csv("data/hospital_healthcare_data.csv", index=False)
print(f"Saved data/hospital_healthcare_data.csv ({len(df)} rows)")

# Generate dark-theme healthcare preview chart for README
fig, axes = plt.subplots(1, 2, figsize=(13, 5), dpi=150)
fig.patch.set_facecolor("#0B1120")

dept_rev = df.groupby("Department")["Total_Bill_INR"].sum().sort_values() / 1e5
axes[0].barh(dept_rev.index, dept_rev.values, color="#3B82F6", height=0.55)
axes[0].set_title("Department Revenue Generation (₹ Lakhs)", color="white", fontsize=11, fontweight="bold", pad=12)
axes[0].set_facecolor("#111827")
axes[0].tick_params(colors="#CBD5E1")
for spine in axes[0].spines.values():
    spine.set_color("#1E293B")
for idx, val in enumerate(dept_rev.values):
    axes[0].text(val + 3, idx, f"₹{val:.1f}L", va="center", color="white", fontsize=9)

adm_counts = df["Admission_Type"].value_counts()
colors = ["#06B6D4", "#10B981", "#8B5CF6", "#F59E0B"]
axes[1].pie(
    adm_counts.values,
    labels=adm_counts.index,
    autopct="%1.1f%%",
    startangle=135,
    colors=colors,
    textprops={"color": "white", "fontsize": 9},
    wedgeprops={"width": 0.45, "edgecolor": "#0B1120"},
)
axes[1].set_title("Patient Volume by Admission Type", color="white", fontsize=11, fontweight="bold", pad=12)

plt.tight_layout()
plt.savefig("images/dashboard_preview.png", facecolor=fig.get_facecolor())
print("Saved images/dashboard_preview.png")