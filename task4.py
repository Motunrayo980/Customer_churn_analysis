import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
# Load the cleaned dataset
df = pd.read_csv('customer_churn_cleaned.csv')
#create tenure categories
df['tenure_group'] = pd.cut(df['tenure'], bins=[0, 12, 36, df['tenure'].max()], labels=['0-12', '13-36', '37+ Months'],
include_lowest=True
)
tenure_counts = df['tenure_group'].value_counts()

plt.figure()
plt.pie(tenure_counts, labels=tenure_counts.index, autopct='%1.1f%%')
plt.title("Customer Tenure Distribution")
plt.show()

plt.figure()
plt.pie(tenure_counts, labels=tenure_counts.index, autopct='%1.1f%%')
plt.gca().add_artist(plt.Circle((0, 0), 0.40))
plt.title("Customer Tenure Distribution (Donut Chart)")
plt.show()
#clustered bar chart 
avg_charges = df.groupby('tenure_group')['monthly_charges'].mean()
plt.figure()
bars = plt.bar(avg_charges.index, avg_charges.values, color=['skyblue', 'salmon', 'lightgreen'])

plt.title("Average Monthly Charges by Tenure Group")
plt.xlabel("Tenure Group")
plt.ylabel("Average Monthly Charges")

#add annotations
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 0.5, round(yval, 2), ha='center', va='bottom')

    #interactive visualiztaion
    fig = px.bar(
        df,
        x='tenure_group',
        y='monthly_charges',
        color='tenure_group',
        title="Interactive Monthly Charges by Tenure Group",
    )
    fig.show()