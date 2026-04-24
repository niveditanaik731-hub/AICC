import pandas as pd

# Load dataset (replace 'your_dataset.csv' with actual file name)
df = pd.read_csv("dataset.csv.txt")

# Display top rows
print("---- Top 5 Rows ----")
print(df.head())

# Find column with highest value (numeric only)
numeric_cols = df.select_dtypes(include=['number'])
highest_value_col = numeric_cols.max().idxmax()
highest_value = numeric_cols[highest_value_col].max()
print(f"\nColumn with highest value: {highest_value_col} ({highest_value})")

# Count missing values
missing_counts = df.isnull().sum()
print("\n---- Missing Values ----")
print(missing_counts)

# Generate insights
print("\n---- Insights ----")
print(f"1. Dataset has {df.shape[0]} rows and {df.shape[1]} columns.")
print(f"2. The column '{highest_value_col}' contains the highest numeric value ({highest_value}).")
print(f"3. There are {missing_counts.sum()} total missing values across the dataset.")
print(f"4. Columns with most missing data: {missing_counts.sort_values(ascending=False).head(1).index[0]} ({missing_counts.max()} missing).")
print(f"5. Numeric columns available: {list(numeric_cols.columns)}")
