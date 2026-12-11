import pandas as pd
import numpy as np
from pathlib import Path

# Reproducible random data
rng = np.random.default_rng(42)

departments = ["IT", "HR", "Finance"]
records = []

for department in departments:

    for _ in range(100):

        age = int(rng.integers(22, 46))
        experience = int(rng.integers(1, 16))

        if department == "IT":
            salary = 22000 + experience * 8500 + rng.normal(0, 9000)

        elif department == "HR":
            salary = 18000 + experience * 5500 + rng.normal(0, 7000)

        else:
            salary = 25000 + experience * 7000 + rng.normal(0, 8500)

        salary = max(15000, int(salary))

        records.append({
            "Age": age,
            "Salary": salary,
            "Experience": experience,
            "Department": department
        })

# Create and shuffle the dataset
df = pd.DataFrame(records)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save CSV in the data folder
output_path = Path(__file__).resolve().parent / "employee_data.csv"

df.to_csv(output_path, index=False)

print("Dataset created successfully!")
print("Total rows:", len(df))
print("\nDepartment distribution:")
print(df["Department"].value_counts())
print("\nSaved at:", output_path)