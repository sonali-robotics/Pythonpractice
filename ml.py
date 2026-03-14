# Handing missing data using typas
import pandas as pd
data = {'Name': ['sonali', 'ram', 'sona', 'sonu', 'om'],
        'Age': [25, 23, None, 22, None],
        'salary': [12000, 23000, 40000, None, None],
        }
df = pd.DataFrame(data)
print("Original DataFrame")
print(df)

print(df.isnull().sum())
df_drop = df.dropna()
print(df_drop)
# data filling ka liya
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['salary'].fillna(df['salary'].mean(), inplace=True)
print(df)
