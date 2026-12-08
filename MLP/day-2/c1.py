## Train test slip simple
import pandas as pd

df = pd.DataFrame({
    "hours": [5, 2, 8, 1, 6],
    "attendance": [90, 60, 95, 40, 80],
    "previous_marks": [75, 35, 85, 25, 70],
    "passed": [1, 0, 1, 0, 1]
})

X = df.drop(columns=["passed"])
y = df["passed"]

print(X)
print(y)