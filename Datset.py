import pandas as pd
import numpy as np
import os
file_name = "movies_dirty_dataset.xlsx"   
if not os.path.exists(file_name):
    print(" File not found. Check name or location.")
    print("Files available:", os.listdir())
    exit()
df = pd.read_excel(file_name)
print(" File loaded successfully")
df = df.drop_duplicates()
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
for col in ['Genre', 'Language', 'Country', 'Director', 'Cast_Lead']:
    if col in df.columns:
        df[col] = df[col].astype(str).str.title()
if 'Box_Office_USD' in df.columns:
    df['Box_Office_USD'] = df['Box_Office_USD'].astype(str).str.replace(r'[$,]', '', regex=True)
    df['Box_Office_USD'] = pd.to_numeric(df['Box_Office_USD'], errors='coerce')
for col in ['Release_Year', 'IMDB_Rating', 'Runtime_mins']:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')
if 'IMDB_Rating' in df.columns:
    df.loc[(df['IMDB_Rating'] > 10) | (df['IMDB_Rating'] < 0), 'IMDB_Rating'] = np.nan

if 'Runtime_mins' in df.columns:
    df.loc[df['Runtime_mins'] <= 0, 'Runtime_mins'] = np.nan

if 'Box_Office_USD' in df.columns:
    df.loc[df['Box_Office_USD'] < 0, 'Box_Office_USD'] = np.nan
if 'Genre' in df.columns:
    df['Genre'] = df['Genre'].replace({
        'Sci Fi': 'Sci-Fi',
        'Com.': 'Comedy'
    })
df = df.fillna({
    'Director': "Unknown",
    'Cast_Lead': "Unknown",
    'Language': "Unknown",
    'Country': "Unknown"
})
if 'IMDB_Rating' in df.columns:
    df['IMDB_Rating'] = df['IMDB_Rating'].fillna(df['IMDB_Rating'].mean())

if 'Runtime_mins' in df.columns:
    df['Runtime_mins'] = df['Runtime_mins'].fillna(df['Runtime_mins'].median())

if 'Release_Year' in df.columns:
    df['Release_Year'] = df['Release_Year'].fillna(df['Release_Year'].median())

if 'Box_Office_USD' in df.columns:
    df['Box_Office_USD'] = df['Box_Office_USD'].fillna(df['Box_Office_USD'].median())
if 'Title' in df.columns:
    df = df.dropna(subset=['Title'])
    df['Title'] = df['Title'].str.strip()
df = df.reset_index(drop=True)
print("\nRemaining missing values:\n")
print(df.isnull().sum())
print("\nSample data:\n")
print(df.head())
output_file = "cleaned_movies.xlsx"
if os.path.exists(output_file):
    output_file = "cleaned_movies_new.xlsx"
df.to_excel(output_file, index=False)
print(f"\n Done! File saved as: {output_file}")