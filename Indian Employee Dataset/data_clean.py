# import necessary libraries
import pandas as pd
import numpy as np

# load the dataset
df=pd.read_csv("Indian Employee Dataset/indian_employee_data.csv")
print(df.head(5))

# checking missing values
print("Check the missing values")
print(df.isnull().sum())

# fill the missing values
df["Salary (INR)"].fillna(df["Salary (INR)"].mean(),inplace=True)

df["Performance Rating"].fillna(df["Performance Rating"].median(),inplace=True)

df.replace([np.inf,-np.inf],np.nan,inplace=True)

num_cols = df.select_dtypes(include=np.number).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].mean())

# remove duplicate records
df.drop_duplicates(inplace=True)

# replace negative salary
df["Salary (INR)"]=np.where(df["Salary (INR)"]<0,df["Salary (INR)"].mean(),df["Salary (INR)"])

salary_mean=df["Salary (INR)"].mean()
salary_std=df["Salary (INR)"].std()
lower_bound=salary_mean-(3*salary_std)
upper_bound=salary_mean+(3*salary_std)

# remove the rows in which salary is to high to low
df = df[(df["Salary (INR)"] >= lower_bound) & (df["Salary (INR)"] <= upper_bound)]

df.to_csv("Cleaned data.csv",index=False)

print("Data is cleaned and save ass a file name cleaned data.csv")

