import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("================================")
print("       NOURISH AI")
print("================================")

# Load food waste data from CSV
file_path = "data/raw/food_waste.csv"

df = pd.read_csv(file_path)

print("\nFOOD WASTE RECORDS")
print(df)

# Calculate total waste
total_waste = np.sum(df["Wasted_kg"])

print("\nTotal food waste:", total_waste, "kg")

# Calculate waste by food type
waste_by_food = df.groupby("Food")["Wasted_kg"].sum()

print("\nWASTE BY FOOD TYPE")
print(waste_by_food)

# Create chart
waste_by_food.plot(kind="bar", figsize=(8, 5))

plt.title("Campus Food Waste Analysis")
plt.xlabel("Food Items")
plt.ylabel("Total Waste (kg)")
plt.tight_layout()
plt.show()

print("\nNourish AI analysis complete!")
# Calculate waste percentage
df["Waste_Percentage"] = (
    df["Wasted_kg"] / df["Prepared_kg"]
) * 100

print("\nWASTE PERCENTAGES")
print(df[["Food", "Prepared_kg", "Wasted_kg", "Waste_Percentage"]])
print("\n================================")
print("       NOURISH AI RECOMMENDATIONS")
print("================================")

for index, row in df.iterrows():

    food = row["Food"]
    waste_percentage = row["Waste_Percentage"]

    if waste_percentage >= 25:
        print(f"WARNING: {food} has high food waste.")
        print("Recommendation: Reduce preparation quantity.")

    elif waste_percentage >= 15:
        print(f"NOTICE: {food} has moderate food waste.")
        print("Recommendation: Monitor student consumption.")

    else:
        print(f"GOOD: {food} has low food waste.")
        print("Recommendation: Maintain current preparation.")

print("\nEnd of recommendations.")