import pandas as pd

# Sample DataFrame
data = {
    'ID': [1, 2, 3],
    'Name': ['Alice123', 'Bob_456', 'Charlie789']
}
df = pd.DataFrame(data)

# Replace numbers with an empty string in the 'Name' column
df['Name'] = df['Name'].str.replace(r'\d+', '', regex=True)

print(df)
