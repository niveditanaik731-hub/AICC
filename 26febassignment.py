# Data Doctor Assignment
# Date: 26/02/2026

import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("dirty_students.csv.txt")
print("---- Original Dataset ----")
print(df)

# Step 2: Handle missing values
# Fill missing Age with average age, missing Score with average score
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Score"].fillna(df["Score"].mean(), inplace=True)

# Step 3: Remove duplicates
df.drop_duplicates(inplace=True)

# Step 4: Standardize text (remove spaces, fix case)
df["Name"] = df["Name"].str.strip().str.title()

# Step 5: Show cleaned dataset
print("\n---- Cleaned Dataset ----")
print(df)

# Step 6: Why cleaning matters (printed explanation)
print("\n---- Why Cleaning Matters ----")
print("1. Missing values can distort averages and trends.")
print("2. Duplicates inflate counts and mislead analysis.")
print("3. Standardized text avoids confusion (e.g., 'rahul' vs 'Rahul').")
print("4. Clean data ensures accurate, reliable insights.")
print("5. Professional datasets build trust in reports and decisions.")
