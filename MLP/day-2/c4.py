# Columns
df = ["age", "income", "visits", "purchased"]

X = df.drop(columns=["purchased"])
y = df["purchased"]
from sklearn.model_selection import train_test_split
X_train, X_val, y_train, y_test = train_test_split(X,y, test_size=0.25, random_state=42, stratify=y)


# i will calculate it from train data 