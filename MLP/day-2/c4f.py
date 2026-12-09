import pandas as pd

df = pd.DataFrame({
    "age": [22, 35, 28, 45, 32, 25, 40, 50, 29, 33],
    "monthly_fee": [200, 500, 300, 800, 400,
                    250, 600, 900, 350, 450],
    "months_active": [2, 12, 5, 24, 8, 3, 18, 30, 6, 10],
    "churn": [1, 0, 0, 0, 1, 1, 0, 0, 1, 0]
})

X = df.drop(columns=["churn"])
y = df["churn"]
from sklearn.model_selection import train_test_split
X_train, X_val, y_train, y_val = train_test_split(X,y, test_size=0.20, random_state=42, stratify=y)

from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score

model = DummyClassifier(strategy="most_frequent")

model.fit(X_train, y_train )
y_pred = model.predict(X_val)

accuracy = accuracy_score(y_val, y_pred)

print(accuracy)