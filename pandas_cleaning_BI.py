import pandas as pd
import numpy as np

df = pd.read_csv("Video_Games_Sales_as_at_22_Dec_2016.csv")

#test test
print(df.head())

print(df.shape)

print(df.columns)

print(df.info())

print(df.isnull().sum())

# start cleaning now!!!

# 1. Import Libraries  DONE

# 2. Read Dataset ALSO DONE


# 3. Explore Dataset

print(df.head())
print(df.shape)
print(df.info())
print(df.describe())
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())


# 4. Remove Duplicates

df = df.drop_duplicates()


# 5. Clean Text Columns

text_columns = [
    'Name', 'Platform', 'Genre',
    'Publisher', 'Developer', 'Rating'
]

for col in text_columns:
    df[col] = df[col].str.strip()
    df[col] = df[col].str.replace(r'\s+', ' ', regex=True)


# Standardize Text

df['Platform'] = df['Platform'].str.upper()
df['Genre'] = df['Genre'].str.title()


# 6. Clean Year_of_Release

df['Year_of_Release'] = pd.to_numeric(
    df['Year_of_Release'], errors='coerce'
)

df.loc[
    ~df['Year_of_Release'].between(1980, 2020),
    'Year_of_Release'
] = np.nan

df['Year_of_Release'] = df['Year_of_Release'].astype('Int64')


# 7. Clean Sales Columns

sales_columns = [
    'NA_Sales', 'EU_Sales', 'JP_Sales',
    'Other_Sales', 'Global_Sales'
]

for col in sales_columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')
    df.loc[df[col] < 0, col] = np.nan


# 8. Clean User_Score

df['User_Score'] = df['User_Score'].replace(
    ['tbd', 'excellent', '9O', 'ten', 'N/A'],
    np.nan
)

df['User_Score'] = pd.to_numeric(
    df['User_Score'], errors='coerce'
)

df.loc[
    ~df['User_Score'].between(0, 10),
    'User_Score'
] = np.nan


# 9. Clean Critic_Score

df['Critic_Score'] = pd.to_numeric(
    df['Critic_Score'], errors='coerce'
)

df.loc[
    ~df['Critic_Score'].between(0, 100),
    'Critic_Score'
] = np.nan


# 10. Clean Count Columns

count_columns = ['Critic_Count', 'User_Count']

for col in count_columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')
    df.loc[df[col] < 0, col] = np.nan


# 11. Clean Rating Column

valid_ratings = ['E', 'E10+', 'T', 'M', 'AO', 'EC', 'RP', 'K-A']

df.loc[
    ~df['Rating'].isin(valid_ratings) & df['Rating'].notna(),
    'Rating'
] = np.nan


# 12. Check Missing Values

print("Missing Values:")
print(df.isnull().sum())


# 13. Final Data Inspection

print("Final Shape:", df.shape)
print("Remaining Duplicates:", df.duplicated().sum())
print(df.info())
print(df.head())


# 14. Save Clean Dataset

df.to_csv(
    "Cleaned_Video_Games_Sales.csv",
    index=False
)

print("Data Cleaning Completed Successfully!")
