import pandas as pd

df = pd.read_csv("test.csv")

#filtering - keeping the rows that match a condition

tall_pokemon= df[df["Height"]>=2]

print(tall_pokemon)

print()

heavy_pokemon= df[df["Weight"]>100]
print(heavy_pokemon)

print()

legendre_pokemon= df[df["Legendary"]==1]
print(legendre_pokemon)
print()
ff_pokemon= df[(df["Type1"]=="Fire") & (df["Type2"]== "Flying")]

print(ff_pokemon)