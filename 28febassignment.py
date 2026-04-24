import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("student.csv")

# Assign grades
def grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Score"].apply(grade)

# Bar chart - scores
plt.figure(figsize=(6,4))
plt.bar(df["Name"], df["Score"], color="skyblue")
plt.title("Student Scores")
plt.show()

# Pie chart - grade distribution
plt.figure(figsize=(6,6))
df["Grade"].value_counts().plot.pie(autopct="%1.1f%%")
plt.title("Grade Distribution")
plt.show()

# Histogram - ages
plt.figure(figsize=(6,4))
plt.hist(df["Age"], bins=5, color="lightgreen", edgecolor="black")
plt.title("Age Distribution")
plt.show()
