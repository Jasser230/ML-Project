# ==========================================
# Employee Salary Prediction
# Machine Learning - Linear Regression
# AI Fundamentals Project
# ==========================================

import pandas as pd
import random
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# 1. Generate random dataset (100 employees)
data = {
    "experience_years": [],
    "age": [],
    "education_level": [],
    "salary": []
}

for _ in range(100):
    experience_years = random.randint(0, 20)
    age = random.randint(22, 60)
    education_level = random.randint(1, 3)  # 1=Diploma, 2=Bachelor, 3=Master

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

print("Sample Dataset:")
print(df.head())

# 2. Define features and target
X = df[["experience_years", "age", "education_level"]]
y = df["salary"]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Train model
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Predict
y_pred = model.predict(X_test)

# 6. Evaluate model
mse = mean_squared_error(y_test, y_pred)
print("\nMean Squared Error:", mse)

# 7. Predict salary for a new employee
new_employee = [[5, 30, 2]]  # 5 years experience, age 30, Bachelor
prediction = model.predict(new_employee)

print("\nPredicted Salary:", int(prediction[0]))
