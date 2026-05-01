import pandas as pd

data = {
    "nama": ["Andi", "Budi", "Citra"],
    "nilai": [88, 75, 93]
}

df = pd.DataFrame(data)
print(df)
print("\nRata-rata nilai:"  , df["nilai"].mean())