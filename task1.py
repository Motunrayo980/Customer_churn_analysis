import pandas as pd
df = pd.read_csv('customer_churn.csv')

print (df.head(10))
print ( df.dtypes)
print (df.isnull().sum())
