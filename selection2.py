import pandas as pd

df = pd.read_csv("test.csv",index_col= "Name")

pokemon = input("Enter Pokemon Name: ")

try:
    print(df.loc[pokemon])
except:
    print("Pokemon not found")