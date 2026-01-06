import pandas as pd
import random

# Set seed for reproducibility
random.seed(42)

# Generate the same dataset as in the main program
data = {
    "experience_years": [],
    "age": [],
    "education_level": [],
    "salary": []
}

for _ in range(100):
    experience_years = random.randint(0, 20)
    age = random.randint(22, 60)
    education_level = random.randint(1, 3)

    # Simulated salary formula
    salary = (
        experience_years * 3000 +
        age * 500 +
        education_level * 10000
    )

    data["experience_years"].append(experience_years)
    data["age"].append(age)
    data["education_level"].append(education_level)
    data["salary"].append(salary)

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('employees_data.csv', index=False)
print("Data saved to employees_data.csv")
print(f"Total records: {len(df)}")
print("\nDataset Preview:")
print(df.head(10))
