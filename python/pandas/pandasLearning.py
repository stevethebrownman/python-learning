import pandas as pd

data = [100, 102, 104, 200, 204]

## Converts our array into a series
series = pd.Series(data, index = ['a', 'b', 'c', 'd', 'e'])

#print(series.loc['a'] == series.iloc[0])
#print(series[series < 200])

cals = {"Day 1": 1750,
        "Day 2": 2400,
        "Day 3": 1800}

series = pd.Series(cals)
print(series)

### Dataframes

data = {"Name": ["Spongebob", "Patrick", "Squidward"],
        "Age": [30, 35, 50]
        }

df = pd.DataFrame(data, index = ["Employee 1", "Employee 2", "Employee 3"])

# Adds a new Column
df["Job"] = ["Cook", "N/A", "Cashier"]

# Adds a new Row
new_row = pd.DataFrame([{"Name": "Sandy",
                         "Age": 28,
                         "Job": "Engineer"}], index = ["Employee 4"])

df = pd.concat([df, new_row])

print(df)
print()


### Importing

csv_df = pd.read_csv("username.csv", index_col = "Name")
#print(csv_df)

### Selection


pokemon = "Snorlax"

try:
    print(csv_df.loc[pokemon])

except KeyError:
    print(pokemon + " not found")

### Filtering

ff_pokemon = csv_df[(csv_df["Type1"] == "Fire") &
                    (csv_df["Type2"] == "Flying")]
print(ff_pokemon)

### Aggregation

print(csv_df.mean(numeric_only = True))

group = csv_df.groupby("Type1")

print(group["Height"].mean())

### Data cleaning

#csv_df = csv_df.drop(columns = ["Legendary", "No"])

csv_df = csv_df.fillna({"Type2": "None"})

print(csv_df.to_string())