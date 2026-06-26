import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("dataset.csv")

# Show first 5 rows
print(df.head())

# Histogram
plt.figure(figsize=(6,4))
plt.hist(df.select_dtypes(include='number').iloc[:,0], bins=20)
plt.title("Histogram")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.select_dtypes(include='number').corr(), annot=True, cmap="Blues")
plt.title("Correlation Heatmap")
plt.show()

# Box Plot
plt.figure(figsize=(6,4))
sns.boxplot(data=df.select_dtypes(include='number'))
plt.title("Box Plot")
plt.show()

# Scatter Plot (if at least two numeric columns exist)
numeric = df.select_dtypes(include='number')

if len(numeric.columns) >= 2:
    plt.figure(figsize=(6,4))
    sns.scatterplot(x=numeric.columns[0], y=numeric.columns[1], data=df)
    plt.title("Scatter Plot")
    plt.show()