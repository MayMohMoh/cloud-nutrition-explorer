import pandas as pd

# Load the original Excel dataset
df = pd.read_excel("data/ABBREV.xlsx")

# Explore the dataset
print(df.head())
print(df.shape)
print(df.columns.tolist())

# Select and rename useful columns
columns = {
    "NDB_No": "food_id",
    "Shrt_Desc": "food_name",
    "Energ_Kcal": "calories",
    "Protein_(g)": "protein",
    "Lipid_Tot_(g)": "fat",
    "Carbohydrt_(g)": "carbs",
    "Fiber_TD_(g)": "fiber",
    "Sugar_Tot_(g)": "sugar",
    "Sodium_(mg)": "sodium",
    "Cholestrl_(mg)": "cholesterol"
}

df = df[list(columns.keys())]
df = df.rename(columns=columns)

# Preview the selected data
print(df.head())
print(df.shape)

# Check data quality
print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate food IDs:")
print(df["food_id"].duplicated().sum())

# Format food IDs as five-digit strings
df["food_id"] = df["food_id"].astype(str).str.zfill(5)

# Remove unnecessary spaces from food names
df["food_name"] = df["food_name"].str.strip()

# Convert food names to lowercase
df["food_name"] = df["food_name"].str.lower()

# Preview the cleaned data
print("\nCleaned data:")
print(df.head())

# Export the cleaned dataset to CSV
df.to_csv("data/nutrition_cleaned.csv", index=False)

print("\nCSV file created successfully!")
print("Total food records:", len(df))