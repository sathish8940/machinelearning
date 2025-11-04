# Minor Project: Data Cleaning & Preprocessing Tool
# --------------------------------------------------
# This tool automatically cleans and preprocesses data by:
# 1. Handling missing values
# 2. Removing duplicates
# 3. Detecting and handling outliers

import pandas as pd
import numpy as np

# ---------------------------------------------
# Step 1: Create a sample dataset
# ---------------------------------------------
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Bob', np.nan, 'Frank'],
    'Age': [25, 30, np.nan, 22, 120, 30, 28, 35],
    'Salary': [50000, 54000, 58000, 49000, 600000, 54000, np.nan, 62000],
    'Department': ['HR', 'IT', 'Finance', 'HR', 'IT', 'IT', 'Finance', 'HR']
}

df = pd.DataFrame(data)
print("✅ Original Dataset:\n", df)

# ---------------------------------------------
# Step 2: Handling Missing Values
# ---------------------------------------------
print("\n🔹 Step 2: Handling Missing Values")

# Fill missing numerical values with mean
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Salary'].fillna(df['Salary'].mean(), inplace=True)

# Fill missing categorical values with mode
df['Name'].fillna(df['Name'].mode()[0], inplace=True)

print("After Handling Missing Values:\n", df)

# ---------------------------------------------
# Step 3: Remove Duplicates
# ---------------------------------------------
print("\n🔹 Step 3: Removing Duplicates")

df = df.drop_duplicates()
print("After Removing Duplicates:\n", df)

# ---------------------------------------------
# Step 4: Outlier Detection & Handling (using IQR)
# ---------------------------------------------
print("\n🔹 Step 4: Detecting and Handling Outliers")

Q1 = df['Salary'].quantile(0.25)
Q3 = df['Salary'].quantile(0.75)
IQR = Q3 - Q1

# Define outlier range
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Remove outliers
df_no_outliers = df[(df['Salary'] >= lower_bound) & (df['Salary'] <= upper_bound)]

print(f"Outlier Range: {lower_bound} to {upper_bound}")
print("After Removing Outliers:\n", df_no_outliers)

# ---------------------------------------------
# Step 5: Final Cleaned Dataset Summary
# ---------------------------------------------
print("\n✅ Final Cleaned Dataset Summary:")
print(df_no_outliers.describe(include='all'))
