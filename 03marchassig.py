# Assignment (03/03/2026) - Build Your First Dataset
# Study Hours vs Marks

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Step 1: Create dataset directly in code
data = {
    "StudyHours": [1,2,3,4,5,6,7,8,9,10],
    "Marks": [35,40,50,55,65,70,75,80,88,95]
}
df = pd.DataFrame(data)

print("---- Dataset ----")
print(df)

# Step 2: Identify features (X) and labels (y)
X = df[["StudyHours"]]   # Feature (input)
y = df["Marks"]          # Label (output)

# Step 3: Train simple linear regression model
model = LinearRegression()
model.fit(X, y)

# Step 4: Predict marks for 7 study hours
predicted = model.predict([[7]])
print("\nPredicted marks for 7 study hours:", predicted[0])

# Step 5: Plot scatter + regression line
plt.scatter(X, y, color="blue", label="Actual Data")
plt.plot(X, model.predict(X), color="red", label="Regression Line")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.legend()
plt.show()
