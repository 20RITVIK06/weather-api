import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("C:\\Users\\Ritvik\\OneDrive\\Desktop\\python\\weather.csv.csv")

# 2. Select features & target
X = df[['precipitation', 'temp_max', 'temp_min', 'wind']]
y = df['weather']

# 3. Split data into train & test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Predictions
y_pred = model.predict(X_test)

# 6. Evaluation
print("✅ Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 7. Feature importance (which factor influences prediction most)
importances = model.feature_importances_
plt.bar(X.columns, importances)
plt.title("Feature Importance")
plt.show()

# 8. Example Prediction
sample = [[5.0, 30.0, 20.0, 3.5]]  # precipitation, temp_max, temp_min, wind
prediction = model.predict(sample)
print("🌦️ Predicted Weather for sample:", prediction[0])
