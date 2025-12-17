import pandas as pd

dict = {"name": ["Alice","kofi","John", "Doe", "Smith",], 
        "age": [30, 25, 22, 28, 35], 
        "height": [9, 8, 7, 6, 5],
        "city": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]}

df = pd.DataFrame(dict)
print(df)
df.to_csv("sample.csv", index=False)


