import pandas as pd

# List of dictionaries
data = [
    {'ID': 1, 'Name': 'Alice', 'Age': 25},
    {'ID': 2, 'Name': 'Bob', 'Age': 30},
    {'ID': 3, 'Name': 'Charlie', 'Age': 35}
]

# Create DataFrame from the list of dictionaries
df = pd.DataFrame(data)

# Display the DataFrame
print(df)
