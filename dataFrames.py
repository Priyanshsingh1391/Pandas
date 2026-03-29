import pandas as pd

data = {"Name": ["SpongeBob","Patrick","Squidward"],
        "Age": [40,50,50]
        }

df = pd.DataFrame(data)
df1 = pd.DataFrame(data, index=["Employee 1", "Employee 2", "Employee 3"])

print(df)
print(df1)
print()
print(df1.loc["Employee 2"])
print(df1.iloc[0])

print()

#Add a new column

df["job"] = ["cook","N/A","Cashier"]
print(df)

#Add a new row

new_row = pd.DataFrame([{"Name": "Sandy", "Age": 40, "job": "Engineer"}], index=[3])
df = pd.concat([df, new_row])

print(df)