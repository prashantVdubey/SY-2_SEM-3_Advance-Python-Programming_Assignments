import numpy as np
import pandas as pd

# Set seed so random numbers are reproducible
np.random.seed(42)

# 1. Create a Pandas Series with 10 random integers between 10 and 100
data = np.random.randint(10, 100, size=10)
s = pd.Series(data, index=[f"Item_{i}" for i in range(1, 11)])
print("Pandas Series:\n", s)

# 2. Indexing & Slicing
print("\nElement at index 'Item_3':", s["Item_3"])
print("First 3 elements (iloc[:3]):\n", s.iloc[:3])

# 3. Boolean Filtering (values greater than 50)
filtered = s[s > 50]
print("\nFiltered Values (> 50):\n", filtered)

# 4. Statistical Operations
print("\n--- Statistics ---")
print(f"Mean:    {s.mean():.2f}")
print(f"Median:  {s.median():.2f}")
print(f"Minimum: {s.min()}")
print(f"Maximum: {s.max()}")
