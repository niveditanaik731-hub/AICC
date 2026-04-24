
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Step 1: Create a simple dataset (Size in sq.ft vs Price in lakhs)
data = {
    "Size": [1000, 1200, 1500, 1800, 2000, 2500, 3000],
    "Price": [50, 60, 75, 90, 100, 125, 150]
}
df = pd.DataFrame(data)

print("---- Dataset ----")
print(df)

# Step 2: Identify features (X) and labels (y)
X = df[["Size"]]   # Feature (input)
y = df["Price"]    # Label (output)

# Step 3: Train Linear Regression model
model = LinearRegression()
model.fit(X, y)

# Step 4: Predict price for a new input (e.g., 2200 sq.ft house)
new_size = [[2200]]
predicted_price = model.predict(new_size)
print("\nPredicted price for 2200 sq.ft house:", predicted_price[0], "lakhs")

# Step 5: Plot scatter + regression line
plt.scatter(X, y, color="blue", label="Actual Data")
plt.plot(X, model.predict(X), color="red", label="Regression Line")
plt.xlabel("House Size (sq.ft)")
plt.ylabel("Price (lakhs)")
plt.title("House Size vs Price")
plt.legend()
plt.show()
