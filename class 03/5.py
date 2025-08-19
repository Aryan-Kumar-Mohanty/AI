import pandas as pd

# List of nested dictionaries
data = [
    {"ID": 1, "Name": "Alice", "Details": {"Age": 25, "City": "New York"}},
    {"ID": 2, "Name": "Bob", "Details": {"Age": 30, "City": "Los Angeles"}},
    {"ID": 3, "Name": "Charlie", "Details": {"Age": 35, "City": "Chicago"}}
]

# Flattening the nested dictionary
df = pd.json_normalize(data, sep='_')

# Display the DataFrame
print(df)
