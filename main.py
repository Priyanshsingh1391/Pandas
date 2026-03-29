import pandas as pd

#series = A pandas 1-dimensional labelled array that can hold any data type
            #Think of it like a single column in a spreadheet (1-Dimensional)

data = [100,102,104,200,202]

series = pd.Series(data)

series2 = pd.Series(data, index=["a", "b", "c","d","e"])

print(series)
print(series2)
print(series2.loc["c"])

series2.loc["b"] = 20000

print(series2)

print(series.iloc[1])

print(series[series>=200])


calories = {"Day 1": 1750, "Day 2": 2100,"Day 3": 1700}

series3 = pd.Series(calories)
print(series3)
print(series3.loc["Day 3"])

series3.loc["Day 3"]+= 500

print(series3.loc["Day 3"])