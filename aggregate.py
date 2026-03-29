import pandas as pd

df = pd.read_csv("test.csv")

#find the mean of all column that has numeric value
print(df.mean(numeric_only=True))
print()
print(df.sum(numeric_only=True))
print()
print(df.min(numeric_only=True))
print()
print(df.max(numeric_only=True))


print()

print(df.count())

print()
print("Single column")

#Single column
print(df["Height"].mean())
#similarly all the function

print("groupby")

group = df.groupby("Type1")

print(group["Height"].mean())
print()
print(group["Height"].sum())
