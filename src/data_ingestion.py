import pandas as pd
import numpy as np
import os

# Read data
df = pd.read_csv('https://raw.githubusercontent.com/araJ2/customer-database/master/Ecommerce%20Customers.csv')

# Optional: View column names if needed
# print(df.columns)

# Filter out rows where 'Length of Membership' is <= 1
df = df[df['Length of Membership'] > 1]

# Drop rows with missing values in 'Avg. Session Length'
df.dropna(subset=["Avg. Session Length"], inplace=True)

# Make sure 'data/' directory exists
os.makedirs('data', exist_ok=True)

# Save the cleaned DataFrame
df.to_csv(os.path.join('data', 'customer.csv'), index=False)
