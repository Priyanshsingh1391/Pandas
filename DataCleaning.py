import pandas as pd
#Data cleaning = the process of fixing/ removing:
#                incomplete, incorrect, or irrelevant data.
#               ~75% of work done with Pandas is data cleaning

df = pd.read_csv("test.csv")

#1 Drop irrelevant columns
#df = df.drop(columns=["Legendary"])

print(df)

print()
print()

#to drop columns (here legendary and No
#df =df.drop(columns=["Legendary","No"])

print(df)

print()
print()

#removed the row which has no value with type 2
#df = df.dropna(subset=["Type2"])

#fill any not available value with a string(here "none")
#df = df.fillna({"Type2": "None"})

#fix inconsistent value
#df["Type1"] = df["Type1"].replace({"Grass": "GRASS", "Fire": "FIRE","Water": "WATER"})

#standarise text ( to make all the text lowercase)
#df["Name"] = df["Name"].str.lower()

#Fix data tyes
#df["Legendary"] = df["Legendary"].astype(bool)


#to remove dublicate datas
df= df.drop_duplicates()

print(df.to_string())
