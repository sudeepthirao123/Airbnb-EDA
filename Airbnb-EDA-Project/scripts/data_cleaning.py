
import pandas as pd
import yaml

with open("config/dev.yaml") as f:
    config = yaml.safe_load(f)

df = pd.read_csv(config["data_path"])
df.drop_duplicates(inplace=True)
df['price'] = df['price'].replace('[\$,]', '', regex=True).astype(float)
df = df[df['price'] < 1000]

df.to_csv(config["output_path"] + "cleaned_listings.csv", index=False)
print("Data cleaning completed")
