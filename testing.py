import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv('marketing_AB.csv')

df.head()
 
df.duplicated(subset=['user_id']).sum()
df = df.drop(['Unnamed: 0', 'user_id'], axis=1, inplace=True)
df.columns

df_cat = df[['test_group', 'coverted', 'most_ads_day', 'most_ads_hour']]
df_cat.nunique()

for i in df_cat.columns:
    print(i.upper(), ":", df_cat[i].unique())

### Visualization for 'test_group'
variable = 'test_group'
plt.figure(figsize=(6, 4))

#count plot
plt.subplot(1, 2, 1)
sns.countplot(x=variable, data=df_cat)
plt.title(f'Count Plot - {variable}')

#pie chart
plt.subplot(1, 2, 2)
counts = df_cat[variable].value_counts()
plt.pie(counts, labels=counts.index, autopct='%0.2f%%')
plt.title(f'Pie Chart - {variable}')

plt.tight_layout()
plt.show()


### Visualization for 'coverted'
variable = 'coverted'
plt.figure(figsize=(6, 4))

#count plot
plt.subplot(1, 2, 1)
sns.countplot(x=variable, data=df_cat)
plt.title(f'Count Plot - {variable}')

#pie chart
plt.subplot(1, 2, 2)
counts = df_cat[variable].value_counts()
plt.pie(counts, labels=counts.index, autopct='%0.2f%%')
plt.title(f'Pie Chart - {variable}')

plt.tight_layout()
plt.show()

### Visualization for 'most_ads_day'
variable = 'most_ads_day'
plt.figure(figsize=(6, 4))

#count plot
plt.subplot(1, 2, 1)   
sns.countplot(x=variable, data=df_cat, order=df_cat["most_ads_day"].value_counts().index)
plt.title(f'Count Plot - {variable}')
plt.xticks(rotation=90)

#pie chart
plt.subplot(1, 2, 2)
counts = df_cat[variable].value_counts()
plt.pie(counts, labels=counts.index, autopct='%0.2f%%')
plt.title(f'Pie Chart - {variable}')

plt.tight_layout()
plt.show()

### Visualization for 'most_ads_hour'
variable = 'most_ads_hour'

plt.figure(figsize=(8, 4))
#count plot
plt.subplot(1, 2, 1)
sns.countplot(x=variable, data=df_cat, order=df_cat["most_ads_hour"].value_counts().index)
plt.title(f'Count Plot - {variable}')
plt.xticks(rotation=90)

#pie chart
plt.subplot(1, 2, 2)
counts = df_cat[variable].value_counts()
plt.pie(counts, labels=counts.index, autopct='%0.2f%%')
plt.title(f'Pie Chart - {variable}')

plt.tight_layout()
plt.show()

### variable = 'total_ads_seen'
variable = 'total_ads_seen'

plt.figure(figsize=(6, 4))
#Histogram
plt.subplot(1, 2, 1)    
sns.histplot(x=variable, data=df)
plt.title(f'Histogram - {variable}')

#Pie chart
plt.subplot(1, 2, 2)
sns.boxplot(x=variable, data=df)
plt.title(f'Box Plot - {variable}')

plt.tight_layout()
plt.show()


df["total_ads_seen"].describe()

### variable = 'total_ads'
variable = 'total_ads'

plt.figure(figsize=(6, 4))
#Histogram
plt.subplot(1, 2, 1)    
sns.histplot(x=variable, data=df[df['total_ads_seen']<50])
plt.title(f'Histogram - {variable}')

#Pie chart
plt.subplot(1, 2, 2)
sns.boxplot(x=variable, data=df[df['total_ads_seen']<50])
plt.title(f'Box Plot - {variable}')

plt.tight_layout()
plt.show()

### Bivariate Analysis

df.columns

ct_conversion_test_group = pd.crosstab(df['test_group'], df['coverted'], normalize="index" , margins=True)
ct_conversion_test_group

ct_conversion_test_group.plot(kind='bar', stacked=True, figsize=(8, 6))
plt.title('Conversion Rate by Test Group')

