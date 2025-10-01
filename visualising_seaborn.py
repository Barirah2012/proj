import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Import the dataset using Pandas
# Assuming 'tips.csv' is the name of the dataset file.
# You might need to replace 'tips.csv' with the actual path or URL if it's not a local file.
# For this example, we'll assume it's directly accessible or can be loaded from seaborn's built-in datasets.
try:
    df = pd.read_csv('tips.csv')
except FileNotFoundError:
    print("tips.csv not found. Loading tips dataset from seaborn.")
    df = sns.load_dataset('tips')

print("Dataset imported successfully.")
print("\nFirst 5 rows of the dataset:")
print(df.head())

# 2. Check the distribution of features like size, tip, and the total bill
print("\nDistribution of 'size':")
print(df['size'].describe())
print("\nDistribution of 'tip':")
print(df['tip'].describe())
print("\nDistribution of 'total_bill':")
print(df['total_bill'].describe())

# 3. Create a histogram for feature total bill with KDE parameters
plt.figure(figsize=(10, 6))
sns.histplot(df['total_bill'], kde=True, bins=20)
plt.title('Distribution of Total Bill with KDE')
plt.xlabel('Total Bill')
plt.ylabel('Frequency')
plt.show()

# 4. Create a scatter plot for features total bill (x-axis), tip (y-axis), and time as hue
plt.figure(figsize=(10, 6))
sns.scatterplot(x='total_bill', y='tip', hue='time', data=df)
plt.title('Total Bill vs Tip with Time as Hue')
plt.xlabel('Total Bill')
plt.ylabel('Tip')
plt.show()
sns.pairplot(df, hue='sex') # 'sex' is the column name for gender in the tips dataset
plt.suptitle('Pair Plot of Tips Dataset with Gender as Hue', y=1.02) # Adjust suptitle position
plt.show()