
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/cleaned_listings.csv")

sns.boxplot(x="room_type", y="price", data=df)
plt.title("Room Type vs Price")
plt.savefig("reports/room_type_price.png")
plt.close()

print("EDA completed")
