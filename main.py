import pandas as pd

# Load the CSV
df = pd.read_csv("./data/1st Round 100 Kitsune Chest Opening.csv")

# Dataframe of the chest items
chest_items = df[['pet_name', 'rarity', 'obtain_percentage']
                 ].drop_duplicates().reset_index(drop=True)
chest_items.columns = ['item_name', 'rarity', 'actual_obtain_chance']

# The obtainable chance of each item when opening 50 chest.
open_50_chance = df['pet_name'].head(50).value_counts(normalize=True).mul(100)
# Reset the index so pet_name becomes a column and series becomes a dataframe.
open_50_chance = open_50_chance.reset_index()
open_50_chance.columns = ['item_name', 'obtain_chance']

# Dataframe of unique items when opening 50 chest.
# Merge the obtain chance of unique items on opening of 50 chest.
open_50 = chest_items.merge(
    open_50_chance, how='left', on='item_name').fillna(0)

# The obtainable chance of each item when opening 100 chest.
open_100_chance = df['pet_name'].value_counts(normalize=True).mul(100)
# Reset the index so pet_name becomes a column and series becomes a dataframe.
open_100_chance = open_100_chance.reset_index()
open_100_chance.columns = ['item_name', 'obtain_chance']

# Dataframe of unique items when opening 100 chest.
# Merge the obtain chance of unique items on opening of 100 chest.
open_100 = chest_items.merge(
    open_100_chance, how='left', on='item_name').fillna(0)

print("The obtain chance of each item when opening 50 chest.")
print(open_50)

print("\nThe obtain chance of each item when opening 100 chest.")
print(open_100)
