# Practical 7: Data Preprocessing on Titanic Dataset

# 1. Import libraries
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

# 2. Load dataset
df = pd.read_csv('train1.csv')
print("Dataset loaded successfully!\n")

# 3. Display info and stats
print(df.info())
print(df.describe())

# 4. Check and handle missing values
print("\nMissing values before handling:\n", df.isnull().sum())
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)
print("\nMissing values after handling:\n", df.isnull().sum())

# 5. Detect outliers using IQR
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
    Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
    IQR = Q3 - Q1
    lb, ub = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
    outliers = df[(df[col] < lb) | (df[col] > ub)]
    if not outliers.empty:
        print(f"\nOutliers found in {col}: {len(outliers)}")

# 6. Normalize 'Age' and 'Fare'
scaler = MinMaxScaler()
df[['Age', 'Fare']] = scaler.fit_transform(df[['Age', 'Fare']])
print("\nScaled 'Age' and 'Fare' columns:\n", df[['Age', 'Fare']].head())

# 7. Convert categorical to numeric
df = pd.get_dummies(df, columns=['Sex', 'Embarked'], dtype=int)
print("\nConverted categorical columns to numeric.\n")

# 8. Save modified dataset
df.to_csv('modified_titanic_dataset.csv', index=False)
print("Modified dataset saved successfully!")
