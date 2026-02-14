import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the cleaned dataset
df = pd.read_csv('customer_churn_cleaned.csv')

print ("Summary statistics:")
print(df.describe()) #mean, std,min, max, etc.
print("\nMedian:")
print(df.median(numeric_only=True))
print("\nMode:")
print(df.mode().iloc[0]) #mode can have multiple values, we take the first one
#create histogram
df.hist(figsize=(12, 8))
plt.tight_layout()
plt.show()
#create boxplot
plt.figure(figsize=(12, 6))
sns.boxplot(data=df.select_dtypes(include=['int64', 'float64']))
plt.xticks(rotation=45)
plt.show()
#analyze churn rate
print (df['churn'].value_counts())
sns.countplot(x='churn', data=df)
plt.title('Churn vs Non-Churn')
plt.show()