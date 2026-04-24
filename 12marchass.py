# Assignment (12/03/2026) - Decision Tree on Paper
# Predicting whether you should play outside

import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

# Step 1: Create dataset
data = {
    "Weather": ["Sunny", "Sunny", "Rainy", "Cloudy", "Cloudy", "Sunny"],
    "Temperature": ["Hot", "Mild", "Cool", "Cool", "Hot", "Mild"],
    "Homework": ["Finished", "Not Finished", "Finished", "Finished", "Finished", "Not Finished"],
    "PlayOutside": ["Yes", "No", "No", "Yes", "No", "No"]
}

df = pd.DataFrame(data)

# Step 2: Convert text features into numbers
from sklearn.preprocessing import LabelEncoder
le_weather = LabelEncoder()
le_temp = LabelEncoder()
le_homework = LabelEncoder()
le_play = LabelEncoder()

df["Weather_n"] = le_weather.fit_transform(df["Weather"])
df["Temperature_n"] = le_temp.fit_transform(df["Temperature"])
df["Homework_n"] = le_homework.fit_transform(df["Homework"])
df["PlayOutside_n"] = le_play.fit_transform(df["PlayOutside"])

# Step 3: Train decision tree
X = df[["Weather_n", "Temperature_n", "Homework_n"]]
y = df["PlayOutside_n"]

model = DecisionTreeClassifier()
model.fit(X, y)

# Step 4: Print tree rules
tree_rules = export_text(model, feature_names=["Weather", "Temperature", "Homework"])
print(tree_rules)

# Step 5: Test with new input (Sunny, Mild, Finished)
test = [[le_weather.transform(["Sunny"])[0],
         le_temp.transform(["Mild"])[0],
         le_homework.transform(["Finished"])[0]]]

prediction = model.predict(test)
print("\nPrediction for Sunny, Mild, Finished homework:", le_play.inverse_transform(prediction)[0])
