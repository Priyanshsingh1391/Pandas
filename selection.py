import pandas as pd

df = pd.read_csv("test.csv")

#selection by column
print(df["Name"])
print(df["Name"].to_string())

print()
print(df[["Name","Height", "Weight"]])

#selection by rows
print("selection by rows")
print(df.loc[5])
print(df.loc[5:10],["Name","Height","Weight"])
print(df.loc[5:10:2],["Name","Height","Weight"])