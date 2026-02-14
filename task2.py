import pandas as pd
df = pd.read_csv('customer_churn.csv')
#Handling missing values
print (df.isnull().sum())
#Removing rows with missing values
df = df.dropna()
#Remove duplicates
df = df.drop_duplicates()
#Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
#Save the cleaned dataset to a new CSV file
df.to_csv('customer_churn_cleaned.csv', index=False)