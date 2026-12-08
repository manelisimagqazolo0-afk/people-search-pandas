import json
import pandas as pd
import matplotlib.pyplot as plt

with open("people.json") as f:
    data = json.load(f)

df = pd.DataFrame(data)

# Make 2 charts side by side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle("People Database - Dashboard", fontsize=16, fontweight="bold")

# Chart 1 - Age
ax1.barh(df["name"], df["age"], color="orange")
ax1.set_title("Age of Each Person", color="blue")
ax1.set_xlabel("AGE", color="red")
ax1.set_ylabel("NAME", color="red")
ax1.tick_params(axis='y', rotation=40)
# Chart 2 - Birth Month
month_names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
df["month_names"] = df["birth_month"].apply(lambda x: month_names[int(x)-1])
month_counts = df["month_names"].value_counts().reindex(month_names).fillna(0)
ax2.bar(month_counts.index, month_counts.values, color="skyblue")
ax2.set_title("Birth Months", color="green")
ax2.set_xlabel("Month")
ax2.set_ylabel("How many people")
ax2.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()
