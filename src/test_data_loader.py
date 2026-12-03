
from data.load_data import load_all_datasets


datasets = load_all_datasets()

for name, df in datasets.items():
    print(f"\nDataset: {name}")
    print(f"Shape: {df.shape}")
    print(df.head(2))
